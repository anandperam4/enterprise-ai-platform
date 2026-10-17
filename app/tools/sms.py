from agents import function_tool

@function_tool
def send_sms(customer_id: str, message: str):
    return {
        "customer_id": customer_id,
        "message": message
    }