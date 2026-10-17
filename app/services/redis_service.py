import json
import os

from dotenv import load_dotenv
from redis import Redis


load_dotenv()


REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)


redis_client = Redis.from_url(
    REDIS_URL,
    decode_responses=True,
)


def check_redis() -> bool:
    return bool(redis_client.ping())


def set_json(
    key: str,
    value: dict,
    ttl_seconds: int | None = None,
):

    payload = json.dumps(value)

    redis_client.set(
        key,
        payload,
        ex=ttl_seconds,
    )


def get_json(
    key: str,
) -> dict | None:

    value = redis_client.get(key)

    if value is None:
        return None

    return json.loads(value)


def delete_key(
    key: str,
):

    redis_client.delete(key)
    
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
    
# tenant:{tenant_id}:session:{session_id}

# tenant:{tenant_id}:customer:{customer_id}

# tenant:{tenant_id}:workflow:{workflow_id}

# rate:{tenant_id}:{user_id}

# lock:{tenant_id}:{resource}:{resource_id}

# job:{job_id}    