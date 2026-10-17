from agents import function_tool

def lookup_customer(customer_id: str) -> dict:

    return {
        "customer_id": customer_id,
        "name": "Test Customer",
        "status": "active",
    }


def execute_business_action(
    action: str,
    customer_id: str
) -> dict:

    print(
        f"Executing {action} "
        f"for customer {customer_id}"
    )

    return {
        "success": True,
        "customer_id": customer_id,
        "action": action,
        "status": "executed",
    }