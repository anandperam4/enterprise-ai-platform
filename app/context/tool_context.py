TOOL_DESCRIPTIONS = {

    "lookup_customer":
        "Retrieve the customer's business record.",

    "book_appointment":
        "Create or update an appointment.",

    "send_sms":
        "Send an approved SMS notification.",

    "send_email":
        "Send an approved email.",

    "crm_update":
        "Update an allowed CRM field.",

    "issue_refund":
        "Issue a refund after authorization and approval.",
}

def get_tool_context(
    allowed_tools: list[str]
) -> list[dict]:

    return [
        {
            "name": tool_name,
            "description": (
                TOOL_DESCRIPTIONS.get(
                    tool_name,
                    ""
                )
            ),
        }
        for tool_name in allowed_tools
        if tool_name in TOOL_DESCRIPTIONS
    ]
    
# That means a customer-service agent might see:
# lookup_customer
# book_appointment
# send_sms

# but not:
# issue_refund
# update_policy

# unless authorized.    