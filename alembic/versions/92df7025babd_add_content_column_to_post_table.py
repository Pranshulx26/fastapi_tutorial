"""add content column to post table

Revision ID: 92df7025babd
Revises: 0ab623a9e9f7
Create Date: 2026-05-22 12:39:14.960033

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '92df7025babd'
down_revision: Union[str, Sequence[str], None] = '0ab623a9e9f7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
