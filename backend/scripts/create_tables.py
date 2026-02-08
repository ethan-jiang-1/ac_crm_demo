#!/usr/bin/env python3
"""DEPRECATED: Use `alembic upgrade head` instead.

This script uses Base.metadata.create_all() which bypasses Alembic migrations.
For new environments, run:
    cd backend
    alembic upgrade head
    python scripts/seed_data.py seed
"""
"""Create all database tables including new finance and risk tables."""

import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import create_async_engine
from app.core.config import settings
from app.core.database import Base

# Import all models to register them
from app.models.customer.models import Customer, FollowUpRecord
from app.models.product.models import ProductCategory, Product, ProductVersion
from app.models.quoting.models import Quote, QuoteItem, QuoteTemplate, QuoteApproval
from app.models.order.models import Order, OrderItem, Payment
from app.models.finance.models import ReceivableAging, CollectionTask, CollectionReminder
from app.models.risk.models import CustomerHealthScore, RiskAlert, RiskRule
from app.auth.models import User

DATABASE_URL = settings.DATABASE_URL.replace('postgresql://', 'postgresql+asyncpg://')

async def create_tables():
    """Create all tables."""
    engine = create_async_engine(DATABASE_URL, echo=True)
    
    async with engine.begin() as conn:
        print("Creating all tables...")
        await conn.run_sync(Base.metadata.create_all)
        print("Tables created successfully!")
    
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(create_tables())
