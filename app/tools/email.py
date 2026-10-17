from agents import function_tool

@function_tool
def send_email(customer_id: str, subject: str, body: str):
    return {
        "customer_id": customer_id,
        "subject": subject,
        "body": body
    }