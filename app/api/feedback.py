from fastapi import (
    APIRouter,
    HTTPException,
)

from pydantic import BaseModel

from app.services.feedback_service import (
    save_feedback,
)


router = APIRouter(
    prefix="/feedback",
    tags=["feedback"],
)


class FeedbackRequest(BaseModel):

    workflow_id: str

    tenant_id: str

    user_id: str | None = None

    customer_id: str | None = None

    positive: bool

    category: str

    reason: str | None = None

    original_output: dict | None = None

    corrected_output: dict | None = None


@router.post("")
def submit_feedback(
    request: FeedbackRequest
):

    try:

        record = save_feedback(
            workflow_id=request.workflow_id,
            tenant_id=request.tenant_id,
            user_id=request.user_id,
            customer_id=request.customer_id,
            positive=request.positive,
            category=request.category,
            reason=request.reason,
            original_output=request.original_output,
            corrected_output=request.corrected_output,
        )

        return {
            "success": True,
            "feedback_id": record.id,
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )
        
        
# How I would classify improvements
# Feedback	Likely component to investigate
# Incorrect answer	Prompt / RAG / model
# Wrong action	Agent prompt / routing / LangGraph
# Too long	Prompt
# Bad data	RAG / CRM / integration
# Tool failure	n8n / API / authentication
# Human corrected	Prompt / workflow / policy
# Repeated hallucination	RAG / grounding / model
# Authorization problem	Guardrail / RBAC


# The important principle is that feedback is evidence, not an automatic instruction to the agent.        