from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    Float,
    Integer,
    JSON,
    String,
    Text,
)

from sqlalchemy.orm import Mapped, mapped_column

from app.services.database import Base


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    workflow_id: Mapped[str] = mapped_column(
        String(100),
        index=True,
    )

    tenant_id: Mapped[str | None] = mapped_column(
        String(100),
        index=True,
        nullable=True,
    )

    user_id: Mapped[str | None] = mapped_column(
        String(100),
        index=True,
        nullable=True,
    )

    workflow_name: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True,
    )

    agent_name: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True,
    )

    model: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True,
    )

    input_data: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    tool_calls: Mapped[list | None] = mapped_column(
        JSON,
        nullable=True,
    )

    tool_results: Mapped[list | None] = mapped_column(
        JSON,
        nullable=True,
    )

    decision: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    output_data: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    human_approval: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True,
    )

    latency_ms: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    input_tokens: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    output_tokens: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    total_tokens: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    estimated_cost_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="started",
        index=True,
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )
    
    
    # Don't guess token counts.
    # When you add an OpenAI model call, read actual usage from its response and pass it into the audit service.
    # usage = response.usage