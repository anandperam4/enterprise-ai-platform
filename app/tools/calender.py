from agents import function_tool

@function_tool
def get_available_slots(customer_id: str):
    return {
        "customer_id": customer_id,
        "available_slots": ["09:00", "10:00", "11:00"]  
    }