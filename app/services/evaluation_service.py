from collections import Counter

from app.models.feedback import Feedback
from app.services.database import SessionLocal

from app.models.improvement import (
    ImprovementRecommendation,
)

def get_feedback_summary(
    tenant_id: str
) -> dict:

    db = SessionLocal()

    try:

        records = (
            db.query(Feedback)
            .filter(
                Feedback.tenant_id
                == tenant_id
            )
            .all()
        )

        total = len(records)

        if total == 0:

            return {
                "total": 0,
                "positive": 0,
                "negative": 0,
                "categories": {},
            }

        positive = sum(
            1
            for record in records
            if record.positive
        )

        negative = total - positive

        categories = Counter(
            record.category
            for record in records
            if record.category
        )

        return {
            "total": total,
            "positive": positive,
            "negative": negative,
            "positive_rate": (
                positive / total
            ),
            "categories": dict(
                categories
            ),
        }

    finally:

        db.close()
        
def get_failure_examples(
    tenant_id: str,
    limit: int = 50,
) -> list[dict]:

    db = SessionLocal()

    try:

        records = (
            db.query(Feedback)
            .filter(
                Feedback.tenant_id
                == tenant_id,
                Feedback.positive
                == False,  # noqa: E712
            )
            .order_by(
                Feedback.created_at.desc()
            )
            .limit(limit)
            .all()
        )

        return [
            {
                "workflow_id": item.workflow_id,
                "category": item.category,
                "reason": item.reason,
                "original_output": (
                    item.original_output
                ),
                "corrected_output": (
                    item.corrected_output
                ),
            }
            for item in records
        ]

    finally:

        db.close()        
        
def create_recommendation(
    *,
    tenant_id: str,
    component: str,
    failure_category: str,
    recommendation: str,
    evidence: dict,
):

    db = SessionLocal()

    try:

        record = ImprovementRecommendation(
            tenant_id=tenant_id,
            component=component,
            failure_category=failure_category,
            recommendation=recommendation,
            evidence=evidence,
            status="pending_review",
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return record

    finally:

        db.close()
        
def recommend_improvements(
    tenant_id: str
):

    summary = get_feedback_summary(
        tenant_id
    )

    categories = summary.get(
        "categories",
        {}
    )

    recommendations = []


    if categories.get(
        "wrong_action",
        0
    ) >= 3:

        recommendations.append(
            create_recommendation(
                tenant_id=tenant_id,
                component="prompt",
                failure_category="wrong_action",
                recommendation=(
                    "Review intent classification "
                    "and action-selection instructions."
                ),
                evidence={
                    "count": categories[
                        "wrong_action"
                    ]
                },
            )
        )


    if categories.get(
        "tool_failure",
        0
    ) >= 3:

        recommendations.append(
            create_recommendation(
                tenant_id=tenant_id,
                component="tool",
                failure_category="tool_failure",
                recommendation=(
                    "Review tool timeout, retry, "
                    "authentication, and payload handling."
                ),
                evidence={
                    "count": categories[
                        "tool_failure"
                    ]
                },
            )
        )


    if categories.get(
        "bad_data",
        0
    ) >= 3:

        recommendations.append(
            create_recommendation(
                tenant_id=tenant_id,
                component="data",
                failure_category="bad_data",
                recommendation=(
                    "Review CRM/RAG source quality "
                    "and retrieval filters."
                ),
                evidence={
                    "count": categories[
                        "bad_data"
                    ]
                },
            )
        )


    if categories.get(
        "too_long",
        0
    ) >= 3:

        recommendations.append(
            create_recommendation(
                tenant_id=tenant_id,
                component="prompt",
                failure_category="too_long",
                recommendation=(
                    "Review response-length "
                    "instructions."
                ),
                evidence={
                    "count": categories[
                        "too_long"
                    ]
                },
            )
        )


    return recommendations
# The >= 3 threshold above is only a development example. For production, make thresholds configurable per tenant rather than hard-coding them.       

def review_recommendation(
    *,
    recommendation_id: int,
    reviewer_id: str,
    approved: bool,
    notes: str | None = None,
):

    db = SessionLocal()

    try:

        record = (
            db.query(
                ImprovementRecommendation
            )
            .filter(
                ImprovementRecommendation.id
                == recommendation_id
            )
            .first()
        )

        if record is None:
            raise ValueError(
                "Recommendation not found"
            )


        record.reviewed_by = (
            reviewer_id
        )

        record.review_notes = notes

        if approved:

            record.status = (
                "approved_for_testing"
            )

        else:

            record.status = "rejected"


        db.commit()
        db.refresh(record)

        return record

    finally:

        db.close() 
        
                