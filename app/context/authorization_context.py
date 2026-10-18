def build_authorization_context(
    *,
    user_role: str,
    permissions: list[str],
    human_approval_required: bool = False,
) -> dict:

    return {
        "role": user_role,

        "allowed_actions": permissions,

        "human_approval_required": (
            human_approval_required
        ),
    }
    
# {
#     "role": "customer_service",
#     "allowed_actions": [
#         "book_appointment",
#         "send_service_information"
#     ],
#     "human_approval_required": False
# }    

# Do not put things like:
# access_token
# database password
# JWT secret
# API key
# internal security policy

# into model context.