import redis
from app.config import settings

redis_client = redis.Redis.from_url(settings.REDIS_URL)

def set_cache(key: str, value: str, expire_seconds: int = 3600):
    redis_client.setex(key, expire_seconds, value)

def get_cache(key: str):
    return redis_client.get(key)
