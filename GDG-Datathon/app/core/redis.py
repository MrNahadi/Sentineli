"""
Redis configuration and connection management.
"""
import redis
from app.core.config import settings

# Create Redis connection pool
redis_pool = redis.ConnectionPool.from_url(
    settings.REDIS_URL,
    decode_responses=True,
    max_connections=20
)

# Create Redis client
redis_client = redis.Redis(connection_pool=redis_pool)


def get_redis():
    """
    Get Redis client instance.
    """
    return redis_client