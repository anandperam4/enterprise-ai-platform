import uuid
from datetime import datetime, timezone

from app.models.audit_log import AuditLog
from app.services.database import SessionLocal


def generate_workflow_id() -> str:

    return (
        "WF-"
        + uuid.uuid4().hex[:10].upper()
    )


def create_audit_log(
    *,
    workflow_id: str,
    tenant_id: str | None,
    user_id: str | None,
    workflow_name: str,
    agent_name: str | None = None,
    model: str | None = None,
    input_data: dict | None = None,
) -> None:

    db = SessionLocal()

    try:

        record = AuditLog(

            workflow_id=workflow_id,

            tenant_id=tenant_id,

            user_id=user_id,

            workflow_name=workflow_name,

            agent_name=agent_name,

            model=model,

            input_data=input_data,

            status="started",

            created_at=datetime.now(
                timezone.utc
            ),
        )

        db.add(record)

        db.commit()

    finally:

        db.close()
        
def update_audit_log(
    *,
    workflow_id: str,
    decision: str | None = None,
    tool_calls: list | None = None,
    tool_results: list | None = None,
    output_data: dict | None = None,
    human_approval: bool | None = None,
    latency_ms: float | None = None,
    input_tokens: int | None = None,
    output_tokens: int | None = None,
    total_tokens: int | None = None,
    estimated_cost_usd: float | None = None,
    status: str | None = None,
    error_message: str | None = None,
) -> None:

    # input_tokens=usage.input_tokens,

    # output_tokens=usage.output_tokens,

    # total_tokens=usage.total_tokens,
        
    db = SessionLocal()

    try:

        record = (
            db.query(AuditLog)
            .filter(
                AuditLog.workflow_id
                == workflow_id
            )
            .first()
        )

        if record is None:
            return


        if decision is not None:
            record.decision = decision

        if tool_calls is not None:
            record.tool_calls = tool_calls

        if tool_results is not None:
            record.tool_results = tool_results

        if output_data is not None:
            record.output_data = output_data

        if human_approval is not None:
            record.human_approval = (
                human_approval
            )

        if latency_ms is not None:
            record.latency_ms = latency_ms

        if input_tokens is not None:
            record.input_tokens = input_tokens

        if output_tokens is not None:
            record.output_tokens = output_tokens

        if total_tokens is not None:
            record.total_tokens = total_tokens

        if estimated_cost_usd is not None:
            record.estimated_cost_usd = (
                estimated_cost_usd
            )

        if status is not None:
            record.status = status

        if error_message is not None:
            record.error_message = (
                error_message
            )

        db.commit()

    finally:

        db.close()
        
# Do not blindly log raw customer messages and tool results.
# Healthcare, Insurance and other clients may contain:
# SSNs
# medical information
# policy numbers
# credit cards
# personal addresses
# access tokens
# API keys

# Before saving audit data, add a redaction function. 
        
SENSITIVE_KEYS = {
    "password",
    "api_key",
    "access_token",
    "authorization",
    "ssn",
    "credit_card",
}


def redact_data(data):

    if isinstance(data, dict):

        result = {}

        for key, value in data.items():

            if key.lower() in SENSITIVE_KEYS:

                result[key] = "[REDACTED]"

            else:

                result[key] = redact_data(
                    value
                )

        return result


    if isinstance(data, list):

        return [
            redact_data(item)
            for item in data
        ]


    return data        


# Then before storing:
# input_data = redact_data(    input_data)

# and:

# output_data = redact_data(    output_data)

# That gives you a much safer audit trail.