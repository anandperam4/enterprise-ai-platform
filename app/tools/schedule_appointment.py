from agents import function_tool

@function_tool
def book_appointment(customer_id: str, service_type: str, date: str, time: str):
    return {
        "customer_id": customer_id,
        "service_type": service_type,
        "date": date,
        "time": time
    }