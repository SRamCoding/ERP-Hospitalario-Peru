"""ubicacion_descripcion_caja

Revision ID: b3c4d5e6f7a8
Revises: a7b8c9d0e1f2
Create Date: 2026-09-23 17:40:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'b3c4d5e6f7a8'
down_revision: Union[str, Sequence[str], None] = 'a7b8c9d0e1f2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('sigarh_cajas', sa.Column('ubicacion', sa.String(length=255), nullable=True))
    op.add_column('sigarh_cajas', sa.Column('descripcion', sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column('sigarh_cajas', 'descripcion')
    op.drop_column('sigarh_cajas', 'ubicacion')
