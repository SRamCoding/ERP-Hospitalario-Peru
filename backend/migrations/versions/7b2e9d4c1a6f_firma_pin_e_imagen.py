"""firma_pin_e_imagen

Revision ID: 7b2e9d4c1a6f
Revises: e5f6a7b8c9d0
Create Date: 2026-09-24 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '7b2e9d4c1a6f'
down_revision: Union[str, Sequence[str], None] = 'e5f6a7b8c9d0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users', sa.Column('firma_pin_hash', sa.String(length=255), nullable=True))
    op.add_column('sigarh_empleados', sa.Column('firma_imagen_url', sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column('sigarh_empleados', 'firma_imagen_url')
    op.drop_column('users', 'firma_pin_hash')
