"""add phone number

Revision ID: fe06b3394ebb
Revises: 27e8a2af4656
Create Date: 2026-02-28 10:32:33.688139

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fe06b3394ebb'
down_revision: Union[str, Sequence[str], None] = '27e8a2af4656'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('users', sa.Column('Phone_numer', sa.String, nullable=True))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users', 'Phone_numer')
    pass
