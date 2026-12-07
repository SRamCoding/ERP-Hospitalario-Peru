"""unique_codigo_cama_por_tenant

Revision ID: d3e4f5a6b7c8
Revises: c2d3e4f5a6b7
Create Date: 2026-09-25 00:00:00.000000

crear_cama()/generar_camas() ya rechazaban un `codigo` repetido dentro del
mismo tenant (_codigo_duplicado(), sin filtro de sala -- el codigo es unico
en TODO el hospital, no solo dentro de una Sala), pero esa unicidad solo
vivia en Python: sin lock+constraint, dos requests concurrentes (dos
generaciones masivas, o una generacion y un alta individual al mismo
tiempo) podian leer el mismo set de "codigos usados" antes de que ninguna
hiciera commit, y ambas insertar el mismo codigo sin que la base de datos
lo impidiera.

El codigo ya se normaliza a mayusculas en los validadores de
CamaCreate/CamaUpdate antes de llegar aqui, asi que un unique index comun
sobre (tenant_id, codigo) alcanza -- no hace falta upper() en el indice.
"""
from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'd3e4f5a6b7c8'
down_revision: Union[str, Sequence[str], None] = 'c2d3e4f5a6b7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_unique_constraint(
        "uq_sigarh_camas_tenant_codigo",
        "sigarh_camas",
        ["tenant_id", "codigo"],
    )


def downgrade() -> None:
    op.drop_constraint("uq_sigarh_camas_tenant_codigo", "sigarh_camas", type_="unique")
