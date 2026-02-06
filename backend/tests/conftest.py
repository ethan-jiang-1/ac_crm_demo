"""Test configuration and fixtures.

TRACE: STRUCT-001
"""
import asyncio
import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from app.main import app
from app.core.database import Base, get_db
from app.models.customer.models import Customer, FollowUpRecord

# Test database URL (using same DB for simplicity)
TEST_DATABASE_URL = "postgresql+asyncpg://crm_user:crm_password@localhost:5432/crm_dev"

# Create test engine
test_engine = create_async_engine(
    TEST_DATABASE_URL,
    echo=False,
    future=True
)

# Create test session factory
TestAsyncSessionLocal = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


@pytest_asyncio.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    policy = asyncio.get_event_loop_policy()
    loop = policy.new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="session", autouse=True)
async def setup_test_db():
    """Set up test database."""
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Clean up after tests
    async with test_engine.begin() as conn:
        pass  # Keep tables for inspection


@pytest_asyncio.fixture
async def db_session():
    """Get database session for tests."""
    async with TestAsyncSessionLocal() as session:
        yield session
        # Rollback after each test
        await session.rollback()


@pytest.fixture
def client():
    """Get test client."""
    return TestClient(app)


@pytest_asyncio.fixture
async def async_client(client):
    """Async test client wrapper."""
    return client


@pytest_asyncio.fixture
async def auth_headers(client):
    """Get authentication headers."""
    # Login
    client.post(
        "/api/v1/auth/login/sms/send",
        json={"phone": "13800990000"}
    )
    response = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": "13800990000", "code": "123456"}
    )
    tokens = response.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}


@pytest_asyncio.fixture
async def test_customer(db_session, auth_headers):
    """Create a test customer."""
    from app.services.customer_service import CustomerService
    
    service = CustomerService(db_session)
    customer = await service.create_customer(
        data={
            "name": "测试客户",
            "contact_name": "联系人",
            "phone": "13800990001",
            "industry": "科技",
        },
        owner_id="user_test"
    )
    return customer
