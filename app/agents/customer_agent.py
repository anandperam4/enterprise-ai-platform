from agents import (
    Agent,
    Runner,
    RunConfig,
    trace,
)


customer_agent = Agent(

    name="Customer Agent",

    instructions="""

    Understand the customer's request.

    Determine the appropriate business action.

    Never bypass authorization rules.

    Sensitive actions require human approval.

    Do not expose sensitive customer information.

    """
)

async def run_customer_agent(
    *,
    message: str,
    workflow_id: str,
    tenant_id: str,
    user_id: str,
):

    with trace(

        "Customer Workflow",

        group_id=workflow_id,

        metadata={
            "workflow_id": workflow_id,
            "tenant_id": tenant_id,
            "user_id": user_id,
        },
    ):

        result = await Runner.run(

            customer_agent,

            message,

            run_config=RunConfig(

                workflow_name=(
                    "Customer Workflow"
                ),

                group_id=workflow_id,

                trace_metadata={
                    "workflow_id": workflow_id,
                    "tenant_id": tenant_id,
                },

                trace_include_sensitive_data=False,
            ),
        )

        return result