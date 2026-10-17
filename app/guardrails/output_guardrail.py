# PII exposure
# Unsupported claims
# Missing citations
# Wrong customer
# Unsafe actions

import json
import re

from app.guardrails.common import (
    GuardrailResult,
)


SSN_PATTERN = re.compile(
    r"\b\d{3}-\d{2}-\d{4}\b"
)


CREDIT_CARD_PATTERN = re.compile(
    r"\b(?:\d[ -]*?){13,19}\b"
)


def contains_sensitive_data(
    value,
) -> list[str]:

    text = json.dumps(
        value,
        default=str,
    )

    findings = []

    if SSN_PATTERN.search(text):
        findings.append("ssn")

    if CREDIT_CARD_PATTERN.search(text):
        findings.append(
            "possible_credit_card"
        )

    return findings


def validate_output(
    result: dict,
    expected_customer_id: str,
    citations_required: bool = False,
) -> GuardrailResult:

    violations = []

    #
    # 1. Wrong customer
    #

    returned_customer_id = (
        result.get("customer_id")
    )

    if (
        returned_customer_id
        and returned_customer_id
        != expected_customer_id
    ):

        violations.append(
            "wrong_customer"
        )


    #
    # 2. PII exposure
    #

    sensitive_data = (
        contains_sensitive_data(result)
    )

    for item in sensitive_data:

        violations.append(
            f"pii_exposure:{item}"
        )


    #
    # 3. Unsupported claims
    #

    if result.get(
        "unsupported_claim"
    ) is True:

        violations.append(
            "unsupported_claim"
        )


    #
    # 4. Missing citations
    #

    if citations_required:

        citations = result.get(
            "citations",
            []
        )

        if not citations:

            violations.append(
                "missing_citations"
            )


    #
    # 5. Unsafe action
    #

    if result.get(
        "unsafe_action"
    ) is True:

        violations.append(
            "unsafe_action"
        )


    if violations:

        return GuardrailResult(
            allowed=False,
            reason=(
                "Output failed validation."
            ),
            violations=violations,
        )

    return GuardrailResult(
        allowed=True
    )