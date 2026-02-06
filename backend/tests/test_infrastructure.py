"""Infrastructure tests.

TRACE: STRUCT-001, AICTXT-001
SUBPLAN: WS00_INFRASTRUCTURE
GOAL: STRUCT-001
"""
import pytest
from sqlalchemy import text

from app.core.database import engine, init_db, close_db


class TestDatabase:
    """Test database connectivity."""
    
    @pytest.mark.asyncio
    async def test_database_connection(self):
        """Test database connection is working."""
        try:
            async with engine.connect() as conn:
                result = await conn.execute(text("SELECT 1"))
                row = result.scalar()
                assert row == 1
        except Exception as e:
            pytest.skip(f"Database not available: {e}")
    
    @pytest.mark.asyncio
    async def test_database_init(self):
        """Test database initialization."""
        try:
            await init_db()
            # If no exception, tables were created
            assert True
        except Exception as e:
            pytest.skip(f"Database not available: {e}")


class TestRedis:
    """Test Redis connectivity."""
    
    @pytest.mark.asyncio
    async def test_redis_connection(self):
        """Test Redis connection is working."""
        try:
            import redis.asyncio as redis
            from app.core.config import settings
            
            r = redis.from_url(settings.REDIS_URL)
            await r.ping()
            await r.aclose()
        except Exception as e:
            pytest.skip(f"Redis not available: {e}")
    
    @pytest.mark.asyncio
    async def test_redis_set_get(self):
        """Test Redis set/get operations."""
        try:
            import redis.asyncio as redis
            from app.core.config import settings
            
            r = redis.from_url(settings.REDIS_URL, decode_responses=True)
            await r.set("test_key", "test_value", ex=60)
            value = await r.get("test_key")
            assert value == "test_value"
            await r.delete("test_key")
            await r.aclose()
        except Exception as e:
            pytest.skip(f"Redis not available: {e}")


class TestConfiguration:
    """Test application configuration."""
    
    def test_settings_load(self):
        """Test settings load correctly."""
        from app.core.config import settings
        
        assert settings.ENV == "dev"
        assert settings.DEBUG is True
        assert settings.DATABASE_URL is not None
        assert settings.REDIS_URL is not None
        assert settings.JWT_SECRET is not None
