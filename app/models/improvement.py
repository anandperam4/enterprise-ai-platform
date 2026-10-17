from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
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


class ImprovementRecommendation(Base):

    __tablename__ = "improvement_recommendations"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    tenant_id: Mapped[str] = mapped_column(
        String(100),
        index=True,
    )

    component: Mapped[str] = mapped_column(
        String(100),
    )

    failure_category: Mapped[str] = mapped_column(
        String(100),
    )

    recommendation: Mapped[str] = mapped_column(
        Text,
    )

    evidence: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="pending_review",
        index=True,
    )

    reviewed_by: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    review_notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(
            timezone.utc
        ),
    )
    
# Possible component values:
# prompt
# tool
# workflow
# model
# rag
# data
# guardrail    

# And status:
# pending_review
# approved_for_testing
# rejected
# tested
# approved_for_deployment
# deployed