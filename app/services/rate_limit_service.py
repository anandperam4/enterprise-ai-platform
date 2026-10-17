from app.services.redis_service import (
    redis_client,
)


def is_rate_limited(
    *,
    tenant_id: str,
    user_id: str,
    max_requests: int,
    window_seconds: int,
) -> bool:

    key = (
        f"rate:"
        f"{tenant_id}:"
        f"{user_id}"
    )

    count = redis_client.incr(key)

    if count == 1:
        redis_client.expire(
            key,
            window_seconds,
        )

    return count > max_requests

# Example Use:
    
# if is_rate_limited(
#     tenant_id="TENANT-001",
#     user_id="USER-001",
#     max_requests=30,
#     window_seconds=60,
# ):
#     raise Exception(
#         "Rate limit exceeded"
#     )
    
# For production, make these thresholds configurable rather than hard-coded.    