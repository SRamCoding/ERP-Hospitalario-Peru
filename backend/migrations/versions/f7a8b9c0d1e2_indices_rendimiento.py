"""indices_rendimiento

Revision ID: f7a8b9c0d1e2
Revises: e6f7a8b9c0d1
Create Date: 2026-09-23 19:00:00.000000

Indices compuestos en columnas de filtro/orden frecuentes, identificados en
una auditoria de rendimiento pensando en un ERP grande (muchos hospitales,
miles de empleados/pacientes, años de historial). Son CREATE INDEX puros,
sin cambio de datos ni de tipo -- no deberian requerir ventana de
mantenimiento larga incluso en tablas ya pobladas.
"""
from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'f7a8b9c0d1e2'
down_revision: Union[str, Sequence[str], None] = 'e6f7a8b9c0d1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

_INDICES = [
    ("ix_asistencia_tenant_fecha", "sigarh_registro_asistencia", ["tenant_id", "fecha"]),
    ("ix_asistencia_tenant_empleado", "sigarh_registro_asistencia", ["tenant_id", "empleado_id"]),
    ("ix_asistencia_tenant_estado", "sigarh_registro_asistencia", ["tenant_id", "estado"]),
    ("ix_justificaciones_tenant_estado", "sigarh_justificaciones", ["tenant_id", "estado"]),
    ("ix_justificaciones_tenant_tipo_estado", "sigarh_justificaciones", ["tenant_id", "tipo", "estado"]),
    ("ix_justificaciones_tenant_empleado", "sigarh_justificaciones", ["tenant_id", "empleado_id"]),
    ("ix_empleados_tenant_activo", "sigarh_empleados", ["tenant_id", "is_active"]),
    ("ix_cambios_turno_tenant_estado", "sigarh_cambios_turno", ["tenant_id", "estado"]),
    ("ix_cambios_turno_tenant_fecha", "sigarh_cambios_turno", ["tenant_id", "fecha_original"]),
    ("ix_papeletas_tenant_estado", "sigarh_papeletas", ["tenant_id", "estado"]),
    ("ix_papeletas_tenant_fecha", "sigarh_papeletas", ["tenant_id", "fecha_tramite"]),
    ("ix_citas_tenant_estado", "citas", ["tenant_id", "estado"]),
    ("ix_citas_tenant_patient", "citas", ["tenant_id", "patient_id"]),
    ("ix_programacion_medica_tenant_fecha", "programaciones_medicas", ["tenant_id", "fecha"]),
    ("ix_atenciones_medicas_tenant_estado", "atenciones_medicas", ["tenant_id", "estado"]),
    ("ix_admisiones_emergencia_tenant_estado", "admisiones_emergencia", ["tenant_id", "estado"]),
    ("ix_admisiones_emergencia_tenant_created", "admisiones_emergencia", ["tenant_id", "created_at"]),
    ("ix_atenciones_emergencia_tenant_estado", "atenciones_emergencia", ["tenant_id", "estado"]),
]


def upgrade() -> None:
    for name, table, cols in _INDICES:
        op.create_index(name, table, cols)


def downgrade() -> None:
    for name, table, cols in reversed(_INDICES):
        op.drop_index(name, table_name=table)
