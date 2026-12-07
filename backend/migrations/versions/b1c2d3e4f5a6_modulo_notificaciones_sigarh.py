"""modulo_notificaciones_sigarh

Revision ID: b1c2d3e4f5a6
Revises: a8b9c0d1e2f3
Create Date: 2026-09-24 00:00:00.000000

Antes cualquier cuenta SIGARH del hospital veia el contenido de TODAS las
notificaciones (incluyendo motivos de rechazo de roles/solicitudes que
pertenecen a modulos a los que esa cuenta no tiene acceso). Esta columna
etiqueta cada notificacion con el submodulo SIGARH al que pertenece; NULL
significa notificacion general, visible para cualquiera (compatibilidad
con filas existentes). El filtrado por modulo se hace en
notificaciones/service.py via permiso_incluye().
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'b1c2d3e4f5a6'
down_revision: Union[str, Sequence[str], None] = 'a8b9c0d1e2f3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('notificaciones_sigarh', sa.Column('modulo', sa.String(length=100), nullable=True))


def downgrade() -> None:
    op.drop_column('notificaciones_sigarh', 'modulo')
