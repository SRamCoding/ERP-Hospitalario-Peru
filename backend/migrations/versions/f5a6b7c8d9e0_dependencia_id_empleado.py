"""dependencia_id en sigarh_empleados

Revision ID: f5a6b7c8d9e0
Revises: e4f5a6b7c8d9
Create Date: 2026-09-30 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = 'f5a6b7c8d9e0'
down_revision = 'e4f5a6b7c8d9'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        'sigarh_empleados',
        sa.Column('dependencia_id', postgresql.UUID(as_uuid=True), nullable=True),
    )
    op.create_foreign_key(
        'fk_empleados_dependencia', 'sigarh_empleados', 'sigarh_dependencias',
        ['dependencia_id'], ['id'], ondelete='SET NULL',
    )


def downgrade() -> None:
    op.drop_constraint('fk_empleados_dependencia', 'sigarh_empleados', type_='foreignkey')
    op.drop_column('sigarh_empleados', 'dependencia_id')
