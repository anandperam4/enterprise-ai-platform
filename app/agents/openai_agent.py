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