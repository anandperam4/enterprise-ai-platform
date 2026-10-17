from agents import function_tool

@function_tool
def create_followup(customer_id: str):
    return {
        "customer_id": customer_id,
        "status": "active"
    }