"""riesgo_reprogramacion_citas

Revision ID: e4f5a6b7c8d9
Revises: d3e4f5a6b7c8
Create Date: 2026-09-30 00:00:00.000000

sincronizar_programacion_sigarh() (app/hospital/consulta_externa/service.py)
ya detectaba correctamente cuando una ProgramacionMedica dejaba de estar
vigente (medico ausente por licencia/vacacion aprobada, horario/actividad
desactivado) y contaba las citas pendientes afectadas -- pero ese conteo
(citas_en_riesgo) se descartaba en las 3 llamadas reales a esta funcion,
sin llegar nunca a ninguna pantalla ni marcar nada. Esta columna le da a
esa deteccion un efecto real y consultable.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'e4f5a6b7c8d9'
down_revision: Union[str, Sequence[str], None] = 'd3e4f5a6b7c8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'citas',
        sa.Column('riesgo_reprogramacion', sa.Boolean(), nullable=False, server_default='false'),
    )


def downgrade() -> None:
    op.drop_column('citas', 'riesgo_reprogramacion')
