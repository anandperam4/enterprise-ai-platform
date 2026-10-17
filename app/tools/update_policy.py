from agents import function_tool

@function_tool
def update_policy(customer_id: str, policy_details: dict):
    return {
        "customer_id": customer_id,
        "policy_details": policy_details    
    }