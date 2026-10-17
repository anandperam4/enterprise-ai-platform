from datetime import datetime, timezone

FEEDBACK_CATEGORIES = {
    "correct",
    "incorrect",
    "too_long",
    "wrong_action",
    "bad_data",
    "tool_failure",
    "human_corrected",
}

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    JSON,
    String,
    Text,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.services.database import Base


class Feedback(Base):

    __tablename__ = "feedback"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    workflow_id: Mapped[str] = mapped_column(
        String(100),
        index=True,
    )

    tenant_id: Mapped[str] = mapped_column(
        String(100),
        index=True,
    )

    user_id: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    customer_id: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    positive: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
    )

    category: Mapped[str | None] = mapped_column(
        String(100),
        index=True,
        nullable=True,
    )

    reason: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    original_output: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    corrected_output: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    human_corrected: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(
            timezone.utc
        ),
    )