from fastapi import APIRouter

from app.services.job_status_service import (
    get_job_status,
)


router = APIRouter(
    prefix="/jobs",
    tags=["jobs"],
)

GET /jobs/{job_id}
@router.get("/{job_id}")
def job_status(
    job_id: str
):

    return get_job_status(
        job_id
    )
    
    