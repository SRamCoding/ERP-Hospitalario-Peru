"""backfill_modulo_notificaciones

Revision ID: c2d3e4f5a6b7
Revises: b1c2d3e4f5a6
Create Date: 2026-09-24 12:00:00.000000

La migracion anterior (b1c2d3e4f5a6) agrego la columna `modulo` pero dejo
TODAS las filas existentes en NULL, y el filtro de listar_notificaciones()/
contar_no_leidas() trata NULL como "notificacion general, visible para
cualquiera" -- eso volvia publicas, sin querer, notificaciones historicas
que en su momento SI eran sensibles para un modulo puntual (ej. el motivo
de un rechazo de rol). Mantener compatibilidad hacia atras no debe
significar hacer publico contenido que antes estaba restringido.

Todas las notificaciones SIGARH creadas hasta ahora vienen de los mismos 6
puntos de creacion en creacion_roles/roles_aprobados/roles_pendientes (ver
esos service.py), cada uno con un titulo literal distintivo -- se puede
reclasificar el historial completo por texto de titulo, con el MISMO
modulo que ese punto de creacion usa hoy para las notificaciones nuevas.

Una fila que no calce con ninguno de esos patrones (no deberia existir,
pero por si acaso) se marca con el sentinel '_legado_sin_clasificar', que
nunca coincide con ningun codigo de modulo real -- permiso_incluye()/el
filtro SQL la tratan como "no visible para nadie" (fail-closed) en vez de
"visible para todos" (fail-open), hasta que alguien la reclasifique a mano.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'c2d3e4f5a6b7'
down_revision: Union[str, Sequence[str], None] = 'b1c2d3e4f5a6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

_CLASIFICACION = [
    ("Rol de turno enviado a revisión:%", "sigarh_roles_pendientes.bandeja"),
    ("Rol de turno aprobado:%", "sigarh_creacion_roles"),
    ("Rol de turno rechazado:%", "sigarh_creacion_roles"),
    ("Solicitud de modificación de rol:%", "sigarh_roles_pendientes.solicitudes"),
    ("Solicitud de modificación aprobada:%", "sigarh_roles_aprobados.roles_aprobados"),
    ("Solicitud de modificación rechazada", "sigarh_roles_aprobados.roles_aprobados"),
]

_SENTINEL_SIN_CLASIFICAR = "_legado_sin_clasificar"


def upgrade() -> None:
    conn = op.get_bind()
    for patron_titulo, modulo in _CLASIFICACION:
        conn.execute(
            sa.text(
                "UPDATE notificaciones_sigarh SET modulo = :modulo "
                "WHERE modulo IS NULL AND titulo LIKE :patron"
            ),
            {"modulo": modulo, "patron": patron_titulo},
        )
    conn.execute(
        sa.text(
            "UPDATE notificaciones_sigarh SET modulo = :sentinel WHERE modulo IS NULL"
        ),
        {"sentinel": _SENTINEL_SIN_CLASIFICAR},
    )


def downgrade() -> None:
    # No hay forma de distinguir "era NULL antes de esta migracion" de "se
    # clasifico correctamente" una vez aplicada -- revertir a NULL
    # reintroduciria el problema que esta migracion corrige, asi que el
    # downgrade es deliberadamente un no-op.
    pass
