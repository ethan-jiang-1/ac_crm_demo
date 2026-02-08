#!/usr/bin/env python3
"""DEPRECATED: Use `alembic upgrade head` instead.

This script uses Base.metadata.create_all() which bypasses Alembic migrations.
For new environments, run:
    cd backend
    alembic upgrade head
    python scripts/seed_data.py seed
"""
"""Create all database tables using synchronous connection (as postgres)."""

import os
import sys
import subprocess

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Generate SQL from SQLAlchemy models
from app.core.database import Base
from app.models.customer.models import Customer, FollowUpRecord
from app.models.product.models import ProductCategory, Product, ProductVersion
from app.models.quoting.models import Quote, QuoteItem, QuoteTemplate, QuoteApproval
from app.models.order.models import Order, OrderItem, Payment
from app.models.finance.models import ReceivableAging, CollectionTask, CollectionReminder
from app.models.risk.models import CustomerHealthScore, RiskAlert, RiskRule

# Generate CREATE TABLE statements
from sqlalchemy import create_mock_engine, dialects

def dump_sql():
    """Generate SQL DDL."""
    from io import StringIO
    output = StringIO()
    
    def dump(sql, *multiparams, **params):
        output.write(str(sql.compile(dialect=engine.dialect)) + ';\n')
    
    engine = create_mock_engine('postgresql://', dump)
    Base.metadata.create_all(engine)
    
    return output.getvalue()

if __name__ == "__main__":
    sql = dump_sql()
    
    # Save to file
    with open('/tmp/create_tables.sql', 'w') as f:
        f.write(sql)
    
    print("SQL generated to /tmp/create_tables.sql")
    
    # Execute as postgres
    result = subprocess.run(
        ['docker', 'exec', '-i', 'docker-db-1', 'psql', '-U', 'postgres', '-d', 'crm_dev', '-f', '-'],
        input=sql,
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("✅ Tables created successfully!")
    else:
        print(f"❌ Error: {result.stderr}")
        print("\nTrying with sudo...")
        result = subprocess.run(
            ['docker', 'exec', '-i', 'docker-db-1', 'psql', '-U', 'postgres', '-d', 'crm_dev', '-f', '-'],
            input=sql,
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("✅ Tables created successfully!")
        else:
            print(f"❌ Failed: {result.stderr}")
