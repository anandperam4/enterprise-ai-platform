# the agent to accept generated instructions.

from agents import (
    Agent,
    Runner,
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
    )


    result = await Runner.run(
        agent,
        state["message"],
    )


    return result    



# customer_agent = Agent(

#     name="Customer Agent",

#     instructions="""

#     Understand the customer's request.

#     Determine the appropriate business action.

#     Never bypass authorization rules.

#     Sensitive actions require human approval.

#     Do not expose sensitive customer information.

#     """
# )

# Better production pattern
# Don't recreate everything manually forever.
# Eventually use:
# Static System Prompt
# +
# Dynamic Context Builder
# +
# Actual SDK tools
# +
# Conversation/session

# Conceptually:
# agent = Agent(    name="Customer Agent",    instructions=dynamic_instructions,    tools=authorized_tools,)


# The actual tools list should also be filtered by authorization.
# Don't merely tell the model:
# You cannot use issue_refund

# and still give it the refund tool.
# Better:
# if "issue_refund" in permissions:    tools.append(        issue_refund_tool    )


# Otherwise the tool does not exist for that run.