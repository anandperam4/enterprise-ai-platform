from app.context.system_instructions import (
    SYSTEM_INSTRUCTIONS,
)

from app.context.tenant_context import (
    get_tenant_rules,
)

from app.context.authorization_context import (
    build_authorization_context,
)

from app.context.conversation_context import (
    get_recent_conversation,
)

from app.context.knowledge_context import (
    format_knowledge,
)

from app.context.tool_context import (
    get_tool_context,
)

from app.services.context_service import (
    build_workflow_context,
)


def build_agent_context(
    *,
    tenant_id: str,
    user_role: str,
    permissions: list[str],
    allowed_tools: list[str],
    workflow_state: dict,
    conversation: list[dict],
    relevant_documents: list[dict],
    current_request: str,
) -> dict:

    return {

        "system_instructions":
            SYSTEM_INSTRUCTIONS,

        "tenant_rules":
            get_tenant_rules(
                tenant_id
            ),

        "authorization":
            build_authorization_context(
                user_role=user_role,
                permissions=permissions,
                human_approval_required=(
                    workflow_state.get(
                        "requires_approval",
                        False
                    )
                ),
            ),

        "workflow_state":
            build_workflow_context(
                workflow_state
            ),

        "recent_conversation":
            get_recent_conversation(
                conversation
            ),

        "relevant_knowledge":
            format_knowledge(
                relevant_documents
            ),

        "tools":
            get_tool_context(
                allowed_tools
            ),

        "current_request":
            current_request,
    }
    
# This directly matches this architecture:
# System Instructions
# Tenant Rules
# Authorization Context
# Workflow State
# Recent Conversation
# Relevant Knowledge
# Tool Definitions
# Current Request    

def context_to_prompt(
    context: dict
) -> str:

    tenant_rules = "\n".join(
        f"- {rule}"
        for rule in context[
            "tenant_rules"
        ]
    )


    permissions = "\n".join(
        f"- {permission}"
        for permission in context[
            "authorization"
        ].get(
            "allowed_actions",
            []
        )
    )


    knowledge = "\n\n".join(
        (
            f"Source: "
            f"{item.get('source', 'unknown')}\n"
            f"{item.get('content', '')}"
        )
        for item in context[
            "relevant_knowledge"
        ]
    )


    tools = "\n".join(
        (
            f"- {item['name']}: "
            f"{item['description']}"
        )
        for item in context[
            "tools"
        ]
    )


    return f"""
SYSTEM INSTRUCTIONS

{context["system_instructions"]}


TENANT RULES

{tenant_rules or "- No additional tenant rules."}


AUTHORIZATION

Role:
{context["authorization"].get("role")}

Allowed actions:
{permissions or "- None"}

Human approval required:
{context["authorization"].get(
    "human_approval_required"
)}


CURRENT WORKFLOW

{context["workflow_state"]}


RELEVANT KNOWLEDGE

{knowledge or "No relevant knowledge retrieved."}


AVAILABLE TOOLS

{tools or "- No tools available."}


CURRENT REQUEST

{context["current_request"]}
""".strip()


# Keep conversation separate
# I would not necessarily stringify recent messages into the same giant prompt.
# Instead:
# Instructions/context
# +
# Recent conversation messages
# +
# Current user request

# That keeps roles clear.


# Recommended context budget:
# Don't set a fixed huge context.
# Use something like this logic:

# System Instructions
# Small

# Tenant Rules
# Small

# Authorization
# Very Small

# Workflow State
# Very Small

# Recent Conversation
# 5–10 messages

# Relevant Knowledge
# Top 3–5 chunks

# Tools
# Only relevant tools

# Current Request
# Always included

# That gives you better quality and lower cost.

# Add context-priority levels
# You can formalize priorities:
# | Priority | Context                  |
# |----------|--------------------------|
# | P1       | Security / system instructions |
# | P1       | Authorization |
# | P1       | Tenant rules |
# | P1       | Current request |
# | P2       | Workflow state |
# | P2       | Relevant knowledge |
# | P2       | Allowed tools |
# | P3       | Recent conversation |
# | P4       | Historical memory |

# context becomes too large, remove from the bottom first.

# Never drop:
# security
# authorization
# tenant rules
# current request


# Context Isolation Rules for this Project:
    
# Think of the layers like this:
# Context Retrieval
# = finds relevant information

# Context Isolation
# = controls what the request is allowed to retrieve

# Context Builder
# = decides what retrieved information the model actually sees

# FastAPI
#    ↓
# Authenticated tenant_id
#    ↓
# Context Retrieval Service
#    ↓
# Tenant-isolated database queries
#    ↓
# Context Builder
#    ↓
# OpenAI Agent        