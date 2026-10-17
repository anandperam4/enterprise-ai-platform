from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException
from app.graphs.customer_workflow import customer_workflow


app = FastAPI(
    title="Enterprise AI Platform",
    version="1.0"
)

from app.services.redis_service import (
    check_redis,
)

from app.services.rate_limit_service import (
    is_rate_limited,
)

class CustomerRequest(BaseModel):
    customer_id: str
    message: str

@app.get("/health")
def health():

    redis_ok = False

    try:
        redis_ok = check_redis()

    except Exception:
        redis_ok = False


    return {
        "api": "ok",
        "redis": (
            "ok"
            if redis_ok
            else "unavailable"
        ),
    }


@app.post("/customer-request")
def process_customer_request(
    request: CustomerRequest
):

    initial_state = {
        "customer_id": request.customer_id,
        "message": request.message
    }

    result = customer_workflow.invoke(
        initial_state
    )

    return result


from app.models import feedback
from app.services.tracing_service import (
    configure_tracing
)

from app.api.feedback import (
    router as feedback_router
)

app.include_router(
    feedback_router
)

configure_tracing()


# POST /feedback
# 9. Example thumbs-up feedback
# Call:
# {
#   "workflow_id": "WF-A12345",
#   "tenant_id": "TENANT-001",
#   "user_id": "USER-100",
#   "customer_id": "CUST-1001",
#   "positive": true,
#   "category": "correct",
#   "reason": "Response was accurate"
# }

# 10. Example negative feedback
# {
#   "workflow_id": "WF-A12345",
#   "tenant_id": "TENANT-001",
#   "user_id": "USER-100",
#   "customer_id": "CUST-1001",
#   "positive": false,
#   "category": "wrong_action",
#   "reason": "The agent tried to send a follow-up instead of booking the appointment"
# }

# 11. Example human correction
# This is especially valuable.

# {
#   "workflow_id": "WF-A12345",
#   "tenant_id": "TENANT-001",
#   "user_id": "EMPLOYEE-25",
#   "positive": false,
#   "category": "human_corrected",
#   "reason": "Agent selected wrong action",
#   "original_output": {
#     "action": "send_sales_followup"
#   },
#   "corrected_output": {
#     "action": "book_appointment"
#   }
# }

# Now you have training/evaluation data:
    
# Agent chose:
# send_sales_followup

# Human corrected:
# book_appointment

# This is much more useful than a simple    

if is_rate_limited(
    tenant_id=request.tenant_id,
    user_id=request.user_id,
    max_requests=30,
    window_seconds=60,
):

    raise HTTPException(
        status_code=429,
        detail="Too many requests",
    )
    
from app.api.jobs import (
    router as jobs_router
)

app.include_router(
    jobs_router
)    

