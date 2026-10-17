from app.services.redis_service import (
    get_json,
    set_json,
    delete_key,
)


SESSION_TTL_SECONDS = 1800


def get_session_key(
    tenant_id: str,
    session_id: str,
) -> str:

    return (
        f"tenant:{tenant_id}:"
        f"session:{session_id}"
    )


def save_session(
    *,
    tenant_id: str,
    session_id: str,
    data: dict,
):

    key = get_session_key(
        tenant_id,
        session_id,
    )

    set_json(
        key,
        data,
        ttl_seconds=SESSION_TTL_SECONDS,
    )


def load_session(
    *,
    tenant_id: str,
    session_id: str,
):

    key = get_session_key(
        tenant_id,
        session_id,
    )

    return get_json(key)


def delete_session(
    *,
    tenant_id: str,
    session_id: str,
):

    key = get_session_key(
        tenant_id,
        session_id,
    )

    delete_key(key)