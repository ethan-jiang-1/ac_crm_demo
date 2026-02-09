"""Test configuration and fixtures.

TRACE: STRUCT-001

NOTE: This file configures pytest-asyncio for proper async DB testing.
"""
import asyncio
import os
import pytest
import pytest_asyncio
from sqlalchemy import text, select
from sqlalchemy.ext.asyncio import AsyncSession

# Ensure test DB URL is set before app imports
TEST_DATABASE_URL = "postgresql+asyncpg://crm_user:crm_password@localhost:5432/crm_dev"
os.environ.setdefault("DATABASE_URL", TEST_DATABASE_URL)

from app.core.database import Base, get_db, engine, AsyncSessionLocal, init_db
from app.main import app
from app.auth import routes as auth_routes
from app.auth.service import AuthService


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
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            # Rollback any changes made during the test
            await session.rollback()
            await session.close()


@pytest_asyncio.fixture
async def seed_story_data():
    """Load scenario-driven seed data for integration/E2E tests."""
    from scripts.seed_enhanced import EnhancedDataSeeder

    seeder = EnhancedDataSeeder()
    try:
        await seeder.seed()
    finally:
        await seeder.close()


@pytest_asyncio.fixture
async def story_data(db_session: AsyncSession, seed_story_data):
    """Fetch deterministic story records after seed.

    Returns a dict keyed by story code with model instances.
    """
    from app.models.customer.models import Customer
    from app.models.quoting.models import Quote
    from app.models.order.models import Order
    from app.models.finance.models import CollectionTask
    from app.models.risk.models import RiskAlert
    from app.models.opportunity import Opportunity

    story_codes = [
        "flagship_renewal",
        "expansion_quote_sent",
        "negotiation_pending",
        "overdue_collection",
        "stagnant_quote",
        "lost_competitor",
        "strategic_upgrade",
        "risk_overdue",
        "pilot_following",
    ]

    async def _get_by_story(model, field, story: str):
        pattern = f'%[STORY:{story}]%'
        if model is Customer:
            pattern = f'%\"story\":\"{story}\"%'
        stmt = select(model).where(field.ilike(pattern))
        if hasattr(model, "created_at"):
            stmt = stmt.order_by(model.created_at.desc())
        result = await db_session.execute(stmt)
        return result.scalars().first()

    data = {}
    for story in story_codes:
        customer = await _get_by_story(Customer, Customer.tags, story)
        quote = await _get_by_story(Quote, Quote.description, story)
        order = await _get_by_story(Order, Order.description, story)
        opportunity = await _get_by_story(Opportunity, Opportunity.description, story)
        task = await _get_by_story(CollectionTask, CollectionTask.notes, story)
        alert = await _get_by_story(RiskAlert, RiskAlert.description, story)
        data[story] = {
            "customer": customer,
            "quote": quote,
            "order": order,
            "opportunity": opportunity,
            "collection_task": task,
            "risk_alert": alert,
        }

    return data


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


@pytest_asyncio.fixture(scope="session", autouse=True)
async def initialize_database():
    """Ensure tables exist before running tests."""
    await init_db()
    yield


@pytest_asyncio.fixture(autouse=True)
async def clean_database():
    """Clean database tables between tests to avoid cross-test leakage."""
    yield
    table_names = [f'"{table.name}"' for table in Base.metadata.sorted_tables]
    if not table_names:
        return
    async with engine.begin() as conn:
        await conn.execute(
            text(f"TRUNCATE TABLE {', '.join(table_names)} RESTART IDENTITY CASCADE")
        )


@pytest.fixture(autouse=True)
def reset_auth_service():
    """Reset auth service state between tests (avoid SMS cooldown/lockout)."""
    auth_routes.auth_service = AuthService()
    yield
