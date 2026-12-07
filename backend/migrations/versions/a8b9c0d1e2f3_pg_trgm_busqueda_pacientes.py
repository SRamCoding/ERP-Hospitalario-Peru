"""pg_trgm_busqueda_pacientes

Revision ID: a8b9c0d1e2f3
Revises: f7a8b9c0d1e2
Create Date: 2026-09-23 19:15:00.000000

La busqueda de pacientes usa ILIKE '%texto%' sobre dni/nombres/apellidos y
el numero de historia clinica -- un patron que un indice B-tree normal no
puede acelerar (no hay prefijo fijo). Sin la extension pg_trgm, cada
busqueda hace un seq scan completo de `patients`; con decenas de miles de
pacientes acumulados esto se vuelve lento en cada tecleo del buscador.
"""
from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'a8b9c0d1e2f3'
down_revision: Union[str, Sequence[str], None] = 'f7a8b9c0d1e2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

_INDICES = [
    ("ix_patients_dni_trgm", "patients", "dni"),
    ("ix_patients_first_name_trgm", "patients", "first_name"),
    ("ix_patients_last_name_paterno_trgm", "patients", "last_name_paterno"),
    ("ix_patients_last_name_materno_trgm", "patients", "last_name_materno"),
    ("ix_clinical_records_record_number_trgm", "clinical_records", "record_number"),
]


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS pg_trgm")
    for name, table, column in _INDICES:
        op.execute(
            f'CREATE INDEX {name} ON {table} USING gin ("{column}" gin_trgm_ops)'
        )


def downgrade() -> None:
    for name, table, column in reversed(_INDICES):
        op.execute(f"DROP INDEX IF EXISTS {name}")
