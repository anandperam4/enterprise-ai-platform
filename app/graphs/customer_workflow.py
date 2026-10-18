from typing import TypedDict, Optional
import time
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from app.guardrails.input_guardrail import validate_input

from app.services.background_job_service import enqueue_customer_action
from app.tools.customer_tools import (
    lookup_customer,
    execute_business_action,
)

from app.guardrails.tool_guardrail import (
    check_action_permission,
)

from app.guardrails.output_guardrail import (
    validate_output,
)


from app.services.audit_service import (
    generate_workflow_id,
    create_audit_log,
    update_audit_log,
)

from app.agents.customer_agent import (
    run_customer_agent
)

class CustomerWorkflowState(TypedDict, total=False):
    
    tenant_id: str
    customer_id: str
    message: str
    user_role: str
    intent: Optional[str]
    customer: Optional[dict]

    proposed_action: Optional[str]
    requires_approval: bool
    approved: Optional[bool]
    approval_reason: Optional[str]
    
    workflow_id: str
    user_id: str
    user_role: str 
    tool_calls: list
    tool_results: list
    started_at: float
    
    input_guardrail: dict
    tool_guardrail: dict
    output_guardrail: dict

    blocked: bool

    result: Optional[dict]
    error: Optional[str]
    
    conversation: list
    permissions: list
    allowed_tools: list
    relevant_documents: list
    agent_context: dict


    
def start_audit_node(
    state: CustomerWorkflowState
):

    workflow_id = (
        state.get("workflow_id")
        or generate_workflow_id()
    )

    started_at = time.perf_counter()


    create_audit_log(

        workflow_id=workflow_id,

        tenant_id=state.get(
            "tenant_id"
        ),

        user_id=state.get(
            "user_id"
        ),

        workflow_name=(
            "Customer Workflow"
        ),

        agent_name=(
            "Customer Agent"
        ),

        model=None,

        input_data={
            "customer_id": (
                state.get("customer_id")
            ),

            "message": (
                state.get("message")
            ),
        },
    )

    return {

        "workflow_id": workflow_id,

        "started_at": started_at,

        "tool_calls": [],

        "tool_results": [],
    }

def complete_audit_node(
    state: CustomerWorkflowState
):

    started_at = state.get(
        "started_at"
    )


    latency_ms = None


    if started_at is not None:

        latency_ms = (
            time.perf_counter()
            - started_at
        ) * 1000


    update_audit_log(

        workflow_id=state[
            "workflow_id"
        ],

        output_data=state.get(
            "result"
        ),

        latency_ms=latency_ms,

        status="completed",
    )
    return {}

def input_guardrail_node(
    state: CustomerWorkflowState
):
    result = validate_input(
        message=state.get("message", ""),
        customer_id=state.get("customer_id"),
    )

    return {
        "input_guardrail": {
            "allowed": result.allowed,
            "reason": result.reason,
            "violations": result.violations,
        },
        "blocked": not result.allowed,
    }
    
def route_after_input_guardrail(
    state: CustomerWorkflowState
):

    if state.get("blocked"):

        return "blocked_input"

    return "classify"  

def blocked_input(
    state: CustomerWorkflowState
):
    result = {

        "success": False,

        "status": (
            "blocked_by_input_guardrail"
        ),

        "violations": (
            state[
                "input_guardrail"
            ][
                "violations"
            ]
        ),
    }
    update_audit_log(

        workflow_id=state[
            "workflow_id"
        ],

        output_data=result,

        status="blocked",
    )
    return {
        "result": result
    }
    
def tool_guardrail_node(
    state: CustomerWorkflowState
):
    result = check_action_permission(

        action=state[
            "proposed_action"
        ],

        user_role=state.get(
            "user_role",
            "customer_service"
        ),

        approved=state.get(
            "approved",
            False
        ),
    )
    return {

        "tool_guardrail": {

            "allowed": result.allowed,

            "reason": result.reason,

            "violations": (
                result.violations
            ),
        },

        "blocked": not result.allowed,
    }
    
def route_after_tool_guardrail(
    state: CustomerWorkflowState
):

    if state.get("blocked"):

        return "blocked_tool"

    return "execute"

    
def blocked_tool(
    state: CustomerWorkflowState
):

    result = {

        "success": False,

        "status": (
            "blocked_by_tool_guardrail"
        ),

        "violations": (
            state[
                "tool_guardrail"
            ][
                "violations"
            ]
        ),
    }

    update_audit_log(

        workflow_id=state[
            "workflow_id"
        ],

        output_data=result,

        status="blocked",
    )

    return {
        "result": result
    }    
    
def output_guardrail_node(
    state: CustomerWorkflowState
):
    result = validate_output(

        result=state.get(
            "result",
            {}
        ),

        expected_customer_id=(
            state["customer_id"]
        ),

        citations_required=False,
    )

    if not result.allowed:

        return {

            "output_guardrail": {

                "allowed": False,

                "reason": result.reason,

                "violations": (
                    result.violations
                ),
            },

            "result": {

                "success": False,

                "status": (
                    "blocked_by_output_guardrail"
                ),

                "violations": (
                    result.violations
                ),
            }
        }
    return {

        "output_guardrail": {

            "allowed": True,

            "reason": None,

            "violations": [],
        }
    }  
    
def mark_workflow_failed(
    workflow_id: str,
    error: Exception,
):

    update_audit_log(

        workflow_id=workflow_id,

        status="failed",

        error_message=str(error),
    )   
    
async def agent_decision_node(
    state: CustomerWorkflowState
):

    result = await run_customer_agent(

        message=state["message"],

        workflow_id=state[
            "workflow_id"
        ],

        tenant_id=state[
            "tenant_id"
        ],

        user_id=state.get(
            "user_id",
            "unknown"
        ),
    )

    return {

        "agent_output": (
            result.final_output
        )
    }
    
def execute_async_action(
    state: CustomerWorkflowState
):

    job = enqueue_customer_action(
        tenant_id=state["tenant_id"],
        customer_id=state["customer_id"],
        action=state["proposed_action"],
    )

    return {
        "result": {
            "success": True,
            "status": "queued",
            "job_id": job["job_id"],
        }
    }    
         
# ---------------------------------------------------
# STEP 1 - CLASSIFY CUSTOMER REQUEST
# ---------------------------------------------------

def classify_intent(state: CustomerWorkflowState):

    message = state["message"].lower()

    if "refund" in message:
        intent = "refund"

    elif "cancel" in message:
        intent = "cancel_order"

    elif "insurance" in message and "change" in message:
        intent = "change_insurance_policy"

    elif "medical procedure" in message:
        intent = "schedule_medical_procedure"

    elif "sensitive data" in message:
        intent = "send_sensitive_data"

    elif "appointment" in message or "book" in message:
        intent = "appointment"

    elif "service" in message:
        intent = "service"

    elif "price" in message or "quote" in message:
        intent = "sales"

    else:
        intent = "general"

    return {
        "intent": intent
    }


# ---------------------------------------------------
# STEP 2 - RETRIEVE CUSTOMER
# ---------------------------------------------------

def retrieve_customer(state: CustomerWorkflowState):

    customer = lookup_customer(
        state["customer_id"]
    )

    return {
        "customer": customer
    }


# ---------------------------------------------------
# STEP 3 - DECIDE ACTION
# ---------------------------------------------------

def decide_action(state: CustomerWorkflowState):

    intent = state["intent"]

    action_map = {
        "refund": "issue_refund",
        "cancel_order": "cancel_order",
        "change_insurance_policy": "change_insurance_policy",
        "schedule_medical_procedure": "schedule_medical_procedure",
        "send_sensitive_data": "send_sensitive_customer_data",
        "appointment": "book_appointment",
        "service": "send_service_information",
        "sales": "send_sales_followup",
        "general": "send_general_response",
    }

    action = action_map.get(
        intent,
        "send_general_response"
    )
    
    update_audit_log(

    workflow_id=state[
        "workflow_id"
    ],
    decision=action,
    )
    
    return {
        "proposed_action": action
    }


# ---------------------------------------------------
# STEP 4 - DETERMINE WHETHER HUMAN APPROVAL IS NEEDED
# ---------------------------------------------------

def check_approval_requirement(
    state: CustomerWorkflowState
):

    sensitive_actions = {
        "issue_refund",
        "cancel_order",
        "change_insurance_policy",
        "schedule_medical_procedure",
        "send_sensitive_customer_data",
    }

    requires_approval = (
        state["proposed_action"]
        in sensitive_actions
    )

    return {
        "requires_approval": requires_approval
    }


# ---------------------------------------------------
# STEP 5 - ROUTE REQUEST
# ---------------------------------------------------

def route_for_approval(
    state: CustomerWorkflowState
):

    if state["requires_approval"]:
        return "human_approval"

    return "execute"


# ---------------------------------------------------
# STEP 6 - HUMAN APPROVAL
# ---------------------------------------------------

def human_approval(
    state: CustomerWorkflowState
):

    approval_response = interrupt(
        {
            "type": "human_approval_required",

            "customer_id": state["customer_id"],

            "customer": state.get("customer"),

            "action": state["proposed_action"],

            "message": state["message"],

            "question": (
                "Do you approve this action?"
            ),
        }
    )

    # Expected response:
    #
    # {
    #     "approved": True,
    #     "reason": "Approved by supervisor"
    # }

    approved = approval_response.get(
        "approved",
        False
    )
    
    update_audit_log(

        workflow_id=state[
            "workflow_id"
        ],

        human_approval=approved,
    )

    reason = approval_response.get(
        "reason"
    )

    return {
        "approved": approved,
        "approval_reason": reason
    }


# ---------------------------------------------------
# STEP 7 - ROUTE AFTER HUMAN DECISION
# ---------------------------------------------------

def route_after_human(
    state: CustomerWorkflowState
):

    if state.get("approved") is True:
        return "execute"

    return "rejected"


# ---------------------------------------------------
# STEP 8 - EXECUTE ACTION
# ---------------------------------------------------

def execute_action(
    state: CustomerWorkflowState
):

    tool_call = {

        "tool": (
            "execute_business_action"
        ),

        "action": (
            state["proposed_action"]
        ),

        "customer_id": (
            state["customer_id"]
        ),
    }

    tool_calls = (
        state.get(
            "tool_calls",
            []
        )
        + [tool_call]
    )

    result = execute_business_action(

        action=state[
            "proposed_action"
        ],

        customer_id=state[
            "customer_id"
        ],
    )

    tool_results = (
        state.get(
            "tool_results",
            []
        )
        + [
            {
                "tool": (
                    "execute_business_action"
                ),

                "result": result,
            }
        ]
    )

    update_audit_log(

        workflow_id=state[
            "workflow_id"
        ],

        tool_calls=tool_calls,

        tool_results=tool_results,
    )

    return {

        "result": result,

        "tool_calls": tool_calls,

        "tool_results": tool_results,
    }

# ---------------------------------------------------
# STEP 9 - REJECTED ACTION
# ---------------------------------------------------

def rejected_action(
    state: CustomerWorkflowState
):
    
    result = {

        "success": False,

        "status": (
            "blocked_by_action_guardrail"
        ),

        "violations": (
            state[
                "action_guardrail"
            ][
                "violations"
            ]
        ),
    }

    update_audit_log(

        workflow_id=state[
            "workflow_id"
        ],

        output_data=result,

        status="blocked",
    )

    return {
        "result": {
            "success": False,
            "status": "rejected_by_human",
            "action": state["proposed_action"],
            "reason": state.get(
                "approval_reason"
            ),
        }
    }


# ---------------------------------------------------
# BUILD LANGGRAPH
# ---------------------------------------------------

builder = StateGraph(
    CustomerWorkflowState
)


builder.add_node(
    "classify",
    classify_intent
)

builder.add_node(
    "retrieve_customer",
    retrieve_customer
)

builder.add_node(
    "decide_action",
    decide_action
)

builder.add_node(
    "check_approval",
    check_approval_requirement
)

builder.add_node(
    "human_approval",
    human_approval
)

builder.add_node(
    "execute",
    execute_action
)

builder.add_node(
    "rejected",
    rejected_action
)

builder.add_node(
    "input_guardrail",
    input_guardrail_node,
)

builder.add_node(
    "blocked_input",
    blocked_input,
)

builder.add_node(
    "tool_guardrail",
    tool_guardrail_node,
)

builder.add_node(
    "blocked_tool",
    blocked_tool,
)

builder.add_node(
    "output_guardrail",
    output_guardrail_node,
)

builder.add_node(
    "complete_audit",
    complete_audit_node
)

builder.add_node(
    "agent_decision",
    agent_decision_node
)

# ---------------------------------------------------
# GRAPH EDGES
# ---------------------------------------------------

builder.add_edge(
    START,
    "start_audit"
)
builder.add_edge(
    "start_audit",
    "input_guardrail"
)

builder.add_edge(
    "start_audit",
    start_audit_node
)

builder.add_edge(
    "classify",
    "retrieve_customer"
)

builder.add_edge(
    "retrieve_customer",
    "decide_action"
)

builder.add_edge(
    "decide_action",
    "check_approval"
)


builder.add_conditional_edges(
    "check_approval",
    route_for_approval,
    {
        "human_approval": "human_approval",
        "execute": "execute",
    }
)

builder.add_conditional_edges(
    "input_guardrail",
    route_after_input_guardrail,
    {
        "classify": "classify",
        "blocked_input": "blocked_input",
    }
)

builder.add_conditional_edges(
    "tool_guardrail",
    route_after_tool_guardrail,
    {
        "execute": "execute",
        "blocked_tool": "blocked_tool",
    }
)

builder.add_conditional_edges(
    "human_approval",
    route_after_human,
    {
        "execute": "execute",
        "rejected": "rejected",
    }
)



builder.add_edge(
    "output_guardrail",
    "complete_audit"
)

builder.add_edge(
    "complete_audit",
    END
)

builder.add_edge(
    "rejected",
    END
)

builder.add_edge(
    "blocked_input",
    END
)

builder.add_edge(
    "blocked_tool",
    END
)

builder.add_edge(
    "output_guardrail",
    END
)

# ---------------------------------------------------
# CHECKPOINTER
# ---------------------------------------------------

checkpointer = InMemorySaver()


customer_workflow = builder.compile(
    checkpointer=checkpointer
)

from app.context.context_builder import (
    build_agent_context,
)


def build_context_node(
    state: CustomerWorkflowState
):

    context = build_agent_context(

        tenant_id=state[
            "tenant_id"
        ],

        user_role=state.get(
            "user_role",
            "customer_service"
        ),

        permissions=state.get(
            "permissions",
            []
        ),

        allowed_tools=state.get(
            "allowed_tools",
            []
        ),

        workflow_state=state,

        conversation=state.get(
            "conversation",
            []
        ),

        relevant_documents=state.get(
            "relevant_documents",
            []
        ),

        current_request=state[
            "message"
        ],
    )


    return {
        "agent_context": context
    }
    
  
builder.add_node(
    "build_context",
    build_context_node
) 
    
# graph should become:
# START
#   ↓
# start_audit
#   ↓
# input_guardrail
#   ↓
# retrieve_customer
#   ↓
# retrieve_memory
#   ↓
# retrieve_knowledge
#   ↓
# build_context
#   ↓
# agent_decision
#   ↓
# approval check
#   ↓
# tool_guardrail
#   ↓
# execute
#   ↓
# output_guardrail
#   ↓
# complete_audit
#   ↓
# END
    