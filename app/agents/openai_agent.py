from agents import Agent

customer_agent = Agent(
    name="Customer Service Agent",
    instructions="""
    Understand the customer's request.

    Determine the required business action.

    Never execute sensitive actions without permission.

    Return structured information.
    """    
)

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
# The actual tools list should also be filtered by authorization.
# Don't merely tell the model:
# You cannot use issue_refund

# and still give it the refund tool.
# Better:
# if "issue_refund" in permissions:    tools.append( issue_refund_tool )

# Otherwise the tool does not exist for that run.

