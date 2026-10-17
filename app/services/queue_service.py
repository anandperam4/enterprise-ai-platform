import os

from redis import Redis
from rq import Queue


REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)


queue_connection = Redis.from_url(
    REDIS_URL
)

redis_url = os.environ["REDIS_URL"]

redis_connection = Redis.from_url(
    redis_url
)

default_queue = Queue(
    "default",
    connection=redis_connection
)


default_queue = Queue(
    "default",
    connection=queue_connection,
)


high_priority_queue = Queue(
    "high",
    connection=queue_connection,
)


low_priority_queue = Queue(
    "low",
    connection=queue_connection,
)