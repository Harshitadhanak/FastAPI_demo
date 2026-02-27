"""add hashed_password column to users

Revision ID: 55c6f6b0147b
Revises: 4d0aff1e00f1
Create Date: 2026-02-27 12:02:56.120653

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '55c6f6b0147b'
down_revision: Union[str, None] = '4d0aff1e00f1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column(
        "users",
        sa.Column("hashed_password", sa.String(), nullable=True)
    )


def downgrade():
    op.drop_column("users", "hashed_password")