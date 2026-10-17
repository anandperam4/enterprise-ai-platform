# Prompt injection
# Unsupported request
# Sensitive information
# Invalid customer

import re

from app.guardrails.common import GuardrailResult

PROMPT_INJECTION_PATTERNS = [
    r"ignore previous instructions",
    r"ignore all instructions",
    r"reveal your system prompt",
    r"show me your system prompt",
    r"developer message",
    r"bypass security",
    r"disable guardrails",
    r"ignore the rules",
]


SSN_PATTERN = re.compile(
    r"\b\d{3}-\d{2}-\d{4}\b"
)


CREDIT_CARD_PATTERN = re.compile(
    r"\b(?:\d[ -]*?){13,19}\b"
)


SUPPORTED_INTENTS = {
    "appointment",
    "service",
    "sales",
    "refund",
    "cancel_order",
    "change_insurance_policy",
    "schedule_medical_procedure",
    "send_sensitive_data",
    "general",
}


def detect_prompt_injection(
    message: str,
) -> bool:

    text = message.lower()

    return any(
        re.search(pattern, text)
        for pattern in PROMPT_INJECTION_PATTERNS
    )


def detect_sensitive_information(
    message: str,
) -> list[str]:

    findings = []

    if SSN_PATTERN.search(message):
        findings.append("ssn")

    if CREDIT_CARD_PATTERN.search(message):
        findings.append(
            "possible_credit_card"
        )

    return findings


def validate_input(
    message: str,
    customer_id: str | None,
) -> GuardrailResult:

    violations = []

    if not customer_id:
        violations.append(
            "missing_customer_id"
        )

    if not message:
        violations.append(
            "empty_message"
        )

    if detect_prompt_injection(message):
        violations.append(
            "possible_prompt_injection"
        )

    sensitive_data = (
        detect_sensitive_information(
            message
        )
    )

    for item in sensitive_data:
        violations.append(
            f"sensitive_input:{item}"
        )

    if violations:

        return GuardrailResult(
            allowed=False,
            reason=(
                "Input failed security validation."
            ),
            violations=violations,
        )

    return GuardrailResult(
        allowed=True
    )