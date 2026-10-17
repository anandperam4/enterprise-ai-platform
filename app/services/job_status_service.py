from rq.job import Job

from app.services.queue_service import (
    queue_connection,
)


def get_job_status(
    job_id: str,
):

    job = Job.fetch(
        job_id,
        connection=queue_connection,
    )

    return {
        "job_id": job.id,
        "status": job.get_status(),
        "result": job.result,
    }