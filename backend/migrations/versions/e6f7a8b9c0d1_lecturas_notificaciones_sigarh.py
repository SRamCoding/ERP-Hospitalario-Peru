"""lecturas_notificaciones_sigarh

Revision ID: e6f7a8b9c0d1
Revises: d5e6f7a8b9c0
Create Date: 2026-09-23 18:05:00.000000

Antes `notificaciones_sigarh.is_read` era una sola columna compartida por
todo el personal del hospital: si alguien marcaba una notificacion como
leida, desaparecia para todos. Esta migracion crea una tabla de lecturas
por usuario y elimina la columna compartida.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = 'e6f7a8b9c0d1'
down_revision: Union[str, Sequence[str], None] = 'd5e6f7a8b9c0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('notificaciones_sigarh_lecturas',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('notificacion_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('usuario_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('leida_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['notificacion_id'], ['notificaciones_sigarh.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('notificacion_id', 'usuario_id'),
    )
    op.create_index(op.f('ix_notificaciones_sigarh_lecturas_notificacion_id'), 'notificaciones_sigarh_lecturas', ['notificacion_id'])
    op.create_index(op.f('ix_notificaciones_sigarh_lecturas_usuario_id'), 'notificaciones_sigarh_lecturas', ['usuario_id'])
    op.drop_column('notificaciones_sigarh', 'is_read')


def downgrade() -> None:
    op.add_column('notificaciones_sigarh', sa.Column('is_read', sa.Boolean(), nullable=False, server_default='false'))
    op.drop_index(op.f('ix_notificaciones_sigarh_lecturas_usuario_id'), table_name='notificaciones_sigarh_lecturas')
    op.drop_index(op.f('ix_notificaciones_sigarh_lecturas_notificacion_id'), table_name='notificaciones_sigarh_lecturas')
    op.drop_table('notificaciones_sigarh_lecturas')
