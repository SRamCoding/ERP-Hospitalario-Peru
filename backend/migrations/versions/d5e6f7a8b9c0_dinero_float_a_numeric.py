"""dinero_float_a_numeric

Revision ID: d5e6f7a8b9c0
Revises: c4d5e6f7a8b9
Create Date: 2026-09-23 17:55:00.000000

Convierte a Numeric(12,2) las columnas de dinero que estaban en Float:
Float pierde precision en operaciones aritmeticas (0.1 + 0.2 != 0.3), lo
cual es inaceptable para montos monetarios. Numeric/Decimal representa el
valor exacto. El USING ...::numeric(12,2) conserva los valores ya
guardados, solo cambia como se almacenan.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'd5e6f7a8b9c0'
down_revision: Union[str, Sequence[str], None] = 'c4d5e6f7a8b9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

_COLUMNAS = [
    ('sigarh_planes_seguro', 'precio_referencia'),
    ('sigarh_cajas', 'monto_apertura'),
    ('sigarh_tarifario', 'precio'),
    ('sigarh_examenes_laboratorio', 'precio'),
    ('sigarh_examenes_imagenologia', 'precio'),
    ('sigarh_paquetes', 'precio_total'),
    ('sigarh_medicamentos', 'precio_referencia'),
    ('sigarh_medicamentos', 'precio_referencia_sismed'),
]


def upgrade() -> None:
    for tabla, columna in _COLUMNAS:
        op.alter_column(
            tabla, columna,
            existing_type=sa.Float(),
            type_=sa.Numeric(12, 2),
            postgresql_using=f"{columna}::numeric(12,2)",
        )


def downgrade() -> None:
    for tabla, columna in _COLUMNAS:
        op.alter_column(
            tabla, columna,
            existing_type=sa.Numeric(12, 2),
            type_=sa.Float(),
        )
