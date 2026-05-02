from functools import lru_cache

from redis import Redis
from redis.exceptions import RedisError

from src.core.config import settings


@lru_cache
def get_redis_client() -> Redis:
    return Redis.from_url(settings.redis_url, decode_responses=True)


def check_redis_connection() -> bool:
    try:
        return bool(get_redis_client().ping())
    except RedisError:
        return False
