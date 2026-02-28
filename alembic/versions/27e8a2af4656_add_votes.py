"""add votes

Revision ID: 27e8a2af4656
Revises: 166c28b9a94b
Create Date: 2026-02-28 10:27:05.756988

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '27e8a2af4656'
down_revision: Union[str, Sequence[str], None] = '166c28b9a94b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('votes', sa.Column('user_id', sa.Integer(), nullable=False),
                    sa.Column('post_id', sa.Integer(), nullable=False),
                    sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
                    sa.ForeignKeyConstraint(['post_id'], ['posts.id'], ondelete='CASCADE'),
                    sa.PrimaryKeyConstraint('user_id', 'post_id'))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('votes')
    pass
