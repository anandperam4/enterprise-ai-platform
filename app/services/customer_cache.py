from app.services.redis_service import (
    get_json,
    set_json,
    delete_key,
)


CUSTOMER_CACHE_TTL = 300


def customer_cache_key(
    tenant_id: str,
    customer_id: str,
):

    return (
        f"tenant:{tenant_id}:"
        f"customer:{customer_id}"
    )


def get_cached_customer(
    tenant_id: str,
    customer_id: str,
):

    return get_json(
        customer_cache_key(
            tenant_id,
            customer_id,
        )
    )


def cache_customer(
    *,
    tenant_id: str,
    customer_id: str,
    customer: dict,
):

    set_json(
        customer_cache_key(
            tenant_id,
            customer_id,
        ),
        customer,
        ttl_seconds=CUSTOMER_CACHE_TTL,
    )


def invalidate_customer_cache(
    tenant_id: str,
    customer_id: str,
):

    delete_key(
        customer_cache_key(
            tenant_id,
            customer_id,
        )
    )
    
from app.services.customer_cache import (
    cache_customer,
    get_cached_customer,
)


def lookup_customer(
    tenant_id: str,
    customer_id: str,
) -> dict:

    cached = get_cached_customer(
        tenant_id,
        customer_id,
    )

    if cached:
        return {
            **cached,
            "cache_hit": True,
        }


    # Replace this later with actual
    # PostgreSQL / CRM lookup.

    customer = {
        "customer_id": customer_id,
        "tenant_id": tenant_id,
        "name": "Test Customer",
        "status": "active",
    }


    cache_customer(
        tenant_id=tenant_id,
        customer_id=customer_id,
        customer=customer,
    )


    return {
        **customer,
        "cache_hit": False,
    }    