"""add content to post table

Revision ID: 2c5a69a6238c
Revises: bda2fd7dcd4d
Create Date: 2026-02-27 17:45:11.046210

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2c5a69a6238c'
down_revision: Union[str, Sequence[str], None] = 'bda2fd7dcd4d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String, nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
