from app.services.queue_service import (
    default_queue,
)

from app.tasks.workflow_tasks import (
    execute_customer_action_task,
)

from app.services.background_job_service import (
    enqueue_customer_action,
)

def enqueue_customer_action(
    *,
    tenant_id: str,
    customer_id: str,
    action: str,
):

    job = default_queue.enqueue(
        execute_customer_action_task,
        tenant_id,
        customer_id,
        action,
        job_timeout=300,
    )

    return {
        "job_id": job.id,
        "status": job.get_status(),
    }
    
# Good background jobs:
# Send email
# Send SMS
# Create reports
# Process documents
# Generate embeddings
# CRM synchronization
# Large API calls
# Batch follow-up
# Analytics
# Post-call processing

# Usually don't queue:
# Authentication
# Authorization
# Input guardrail
# Human approval decision
# Simple customer lookup
# Immediate validation