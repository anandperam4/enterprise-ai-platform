from agents import function_tool

@function_tool
def issue_refund(customer_id: str):
    return {
        "customer_id": customer_id,
        "status": "refunded "
    }