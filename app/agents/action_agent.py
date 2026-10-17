customer_agent = Agent(
    name="Customer Agent",
    instructions="Help customers.",
    tools=[lookup_customer]
)
