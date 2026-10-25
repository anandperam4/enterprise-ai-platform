# the agent to accept generated instructions.

from agents import (
    Agent,
    Runner,
)

customer_agent = Agent(

    name="Customer Agent",

    instructions="""

    Understand the customer's request.

    Determine the appropriate business action.

    Never bypass authorization rules.

    Sensitive actions require human approval.

    Do not expose sensitive customer information.
    
    Return structured information.
    """
)

from app.context.context_builder import (
    build_agent_context,
    context_to_prompt,
)


async def run_customer_agent(
    *,
    state: dict,
    permissions: list[str],
    allowed_tools: list[str],
    conversation: list[dict],
    relevant_documents: list[dict],
):

    context = build_agent_context(

        tenant_id=state[
            "tenant_id"
        ],

        user_role=state.get(
            "user_role",
            "customer_service"
        ),

        permissions=permissions,

        allowed_tools=allowed_tools,

        workflow_state=state,

        conversation=conversation,

        relevant_documents=(
            relevant_documents
        ),

        current_request=state[
            "message"
        ],
    )


    instructions = context_to_prompt(
        context
    )


    agent = Agent(
        name="Customer Agent",
        instructions=instructions,
        tools=allowed_tools,
    )


    result = await Runner.run(
        agent,
        state["message"],
    )


    return result 