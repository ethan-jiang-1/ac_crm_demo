"""Test configuration and fixtures.

TRACE: STRUCT-001

NOTE: This file configures pytest-asyncio for proper async DB testing.
"""
import asyncio
import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from app.core.database import Base, get_db
from app.main import app

# Test database URL
TEST_DATABASE_URL = "postgresql+asyncpg://crm_user:crm_password@localhost:5432/crm_dev"

# Create test engine with proper settings for testing
test_engine = create_async_engine(
    TEST_DATABASE_URL,
    echo=False,
    future=True,
    # Important: disable connection pooling for tests
    poolclass=None,
)

# Create test session factory
TestAsyncSessionLocal = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="function")
async def db_session():
    """Get database session for tests.
    
    This fixture creates a new session for each test and rolls back
    all changes after the test completes.
    """
    async with TestAsyncSessionLocal() as session:
        try:
            yield session
        finally:
            # Rollback any changes made during the test
            await session.rollback()
            await session.close()


@pytest.fixture
def client():
    """Get test client."""
    from fastapi.testclient import TestClient
    return TestClient(app)


@pytest_asyncio.fixture
async def auth_headers(client):
    """Get authentication headers for regular user."""
    # Send SMS code
    response = client.post(
        "/api/v1/auth/login/sms/send",
        json={"phone": "13800990000"}
    )
    
    # Verify and get tokens
    response = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": "13800990000", "code": "123456"}
    )
    
    if response.status_code != 200:
        raise Exception(f"Failed to login: {response.json()}")
    
    tokens = response.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}


@pytest_asyncio.fixture
async def admin_headers(client):
    """Get authentication headers for admin user."""
    # Note: In real app, we'd create an admin user
    # For now, we use the same login but tests should mock the role check
    response = client.post(
        "/api/v1/auth/login/sms/send",
        json={"phone": "13800990001"}
    )
    
    response = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": "13800990001", "code": "123456"}
    )
    
    tokens = response.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}
