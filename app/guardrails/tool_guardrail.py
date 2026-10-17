from app.guardrails.common import (
    GuardrailResult,
)


SENSITIVE_ACTIONS = {
    "issue_refund",
    "cancel_order",
    "change_insurance_policy",
    "schedule_medical_procedure",
    "send_sensitive_customer_data",
}


ROLE_PERMISSIONS = {

    "customer_service": {
        "book_appointment",
        "send_service_information",
        "send_sales_followup",
        "send_general_response",
    },

    "supervisor": {
        "book_appointment",
        "send_service_information",
        "send_sales_followup",
        "send_general_response",
        "issue_refund",
        "cancel_order",
    },

    "insurance_specialist": {
        "send_general_response",
        "change_insurance_policy",
    },

    "healthcare_specialist": {
        "send_general_response",
        "schedule_medical_procedure",
    },

    "admin": {
        "*"
    },
}


def check_action_permission(
    action: str,
    user_role: str,
    approved: bool = False,
) -> GuardrailResult:

    permissions = ROLE_PERMISSIONS.get(
        user_role,
        set(),
    )

    if (
        "*" not in permissions
        and action not in permissions
    ):

        return GuardrailResult(
            allowed=False,
            reason="User is not authorized.",
            violations=[
                f"unauthorized_action:{action}"
            ],
        )

    if (
        action in SENSITIVE_ACTIONS
        and not approved
    ):

        return GuardrailResult(
            allowed=False,
            reason=(
                "Human approval is required."
            ),
            violations=[
                "missing_human_approval"
            ],
        )

    return GuardrailResult(
        allowed=True
    )