"""add quote share_token and parent_quote_id fields

Revision ID: 002
Revises: 001
Create Date: 2025-06-01 00:00:01.000000

AC-QUOT-005: share_token for public share links
AC-QUOT-006: parent_quote_id for quote versioning
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '002'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('quotes', sa.Column('share_token', sa.String(64), nullable=True, comment='分享链接token'))
    op.create_index('ix_quotes_share_token', 'quotes', ['share_token'], unique=True)

    op.add_column('quotes', sa.Column('parent_quote_id', sa.String(36), sa.ForeignKey('quotes.id'), nullable=True, comment='父版本报价ID'))


def downgrade() -> None:
    op.drop_column('quotes', 'parent_quote_id')
    op.drop_index('ix_quotes_share_token', table_name='quotes')
    op.drop_column('quotes', 'share_token')
