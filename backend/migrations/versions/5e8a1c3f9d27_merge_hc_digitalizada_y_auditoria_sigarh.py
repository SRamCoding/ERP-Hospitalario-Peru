"""merge hc digitalizada y auditoria sigarh

Revision ID: 5e8a1c3f9d27
Revises: a7d1c3e9b2f4, f5a6b7c8d9e0
Create Date: 2026-10-01 10:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5e8a1c3f9d27'
down_revision: Union[str, Sequence[str], None] = ('a7d1c3e9b2f4', 'f5a6b7c8d9e0')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
