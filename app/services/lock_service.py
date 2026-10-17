from contextlib import contextmanager

from app.services.redis_service import (
    redis_client,
)

from app.services.lock_service import (
    distributed_lock,
)


with distributed_lock(
    lock_name=(
        "refund:"
        "TENANT-001:"
        "CUST-1001"
    )
):

    # issue_refund()
    
@contextmanager
def distributed_lock(
    *,
    lock_name: str,
    timeout_seconds: int = 30,
):

    lock = redis_client.lock(
        name=f"lock:{lock_name}",
        timeout=timeout_seconds,
        blocking_timeout=5,
    )

    acquired = lock.acquire(
        blocking=True
    )

    if not acquired:

        raise RuntimeError(
            "Unable to acquire lock"
        )

    try:

        yield

    finally:

        if lock.owned():
            lock.release()