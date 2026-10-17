from app.tools.customer_tools import (
    execute_business_action,
)


def execute_customer_action_task(
    tenant_id: str,
    customer_id: str,
    action: str,
):

    result = execute_business_action(
        action=action,
        customer_id=customer_id,
    )

    return {
        "tenant_id": tenant_id,
        "customer_id": customer_id,
        "action": action,
        "result": result,
    }