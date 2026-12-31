"""add password columns to users

Revision ID: a1b2c3d4e5f6
Revises: 814355a4162e
Create Date: 2026-12-14 13:47:20

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a1b2c3d4e5f6'
down_revision: Union[str, Sequence[str], None] = '814355a4162e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'users',
        sa.Column('password_hash', sa.String(length=100), nullable=True)
    )
    op.add_column(
        'users',
        sa.Column('password_salt', sa.String(length=100), nullable=True)
    )


def downgrade() -> None:
    op.drop_column('users', 'password_salt')
    op.drop_column('users', 'password_hash')
