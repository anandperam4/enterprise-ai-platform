from app.services.redis_service import (
    get_json,
    set_json,
    delete_key,
)


WORKFLOW_TTL = 3600


def workflow_key(
    tenant_id: str,
    workflow_id: str,
):

    return (
        f"tenant:{tenant_id}:"
        f"workflow:{workflow_id}"
    )


def save_workflow_state(
    *,
    tenant_id: str,
    workflow_id: str,
    state: dict,
):

    set_json(
        workflow_key(
            tenant_id,
            workflow_id,
        ),
        state,
        ttl_seconds=WORKFLOW_TTL,
    )


def get_workflow_state(
    *,
    tenant_id: str,
    workflow_id: str,
):

    return get_json(
        workflow_key(
            tenant_id,
            workflow_id,
        )
    )


def clear_workflow_state(
    *,
    tenant_id: str,
    workflow_id: str,
):

    delete_key(
        workflow_key(
            tenant_id,
            workflow_id,
        )
    )
    
# Redis = temporary state

# PostgreSQL =
# persistent workflow/audit state

# Do not make Redis your authoritative workflow database.    