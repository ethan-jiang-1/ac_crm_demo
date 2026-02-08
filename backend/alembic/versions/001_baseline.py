"""baseline: stamp existing schema

Revision ID: 001
Revises: None
Create Date: 2025-06-01 00:00:00.000000

Empty migration used to mark the existing database as the Alembic baseline.
Run `alembic stamp 001` on an existing DB so Alembic knows the current state.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
