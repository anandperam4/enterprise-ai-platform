from app.models.feedback import (
    Feedback,
    FEEDBACK_CATEGORIES,
)

from app.services.database import (
    SessionLocal,
)


def save_feedback(
    *,
    workflow_id: str,
    tenant_id: str,
    positive: bool,
    category: str,
    user_id: str | None = None,
    customer_id: str | None = None,
    reason: str | None = None,
    original_output: dict | None = None,
    corrected_output: dict | None = None,
) -> Feedback:

    if category not in FEEDBACK_CATEGORIES:
        raise ValueError(
            f"Invalid feedback category: {category}"
        )

    human_corrected = (
        corrected_output is not None
        or category == "human_corrected"
    )

    db = SessionLocal()

    try:

        feedback = Feedback(
            workflow_id=workflow_id,
            tenant_id=tenant_id,
            user_id=user_id,
            customer_id=customer_id,
            positive=positive,
            category=category,
            reason=reason,
            original_output=original_output,
            corrected_output=corrected_output,
            human_corrected=human_corrected,
        )

        db.add(feedback)
        db.commit()
        db.refresh(feedback)

        return feedback

    finally:
        db.close()