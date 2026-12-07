"""hc_documentos_digitalizados

Revision ID: a7d1c3e9b2f4
Revises: 7b2e9d4c1a6f
Create Date: 2026-09-24 23:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'a7d1c3e9b2f4'
down_revision: Union[str, Sequence[str], None] = '7b2e9d4c1a6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('hc_documentos_digitalizados',
    sa.Column('id', sa.UUID(), nullable=False),
    sa.Column('tenant_id', sa.UUID(), nullable=False),
    sa.Column('clinical_record_id', sa.UUID(), nullable=False),
    sa.Column('patient_id', sa.UUID(), nullable=False),
    sa.Column('sistema_origen', sa.String(length=100), nullable=False),
    sa.Column('referencia_externa', sa.String(length=120), nullable=False),
    sa.Column('identificador_paciente', sa.String(length=64), nullable=False),
    sa.Column('tipo_documento', sa.String(length=120), nullable=False),
    sa.Column('fecha_documento', sa.Date(), nullable=True),
    sa.Column('pagina', sa.Integer(), nullable=True),
    sa.Column('texto', sa.Text(), nullable=False),
    sa.Column('imagen', sa.Text(), nullable=True),
    sa.Column('sha256', sa.String(length=64), nullable=False),
    sa.Column('importado_por', sa.String(length=255), nullable=False),
    sa.Column('created_at', sa.DateTime(), nullable=False),
    sa.ForeignKeyConstraint(['clinical_record_id'], ['clinical_records.id'], name='fk_hc_doc_digitalizado_record_id', ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['patient_id'], ['patients.id'], name='fk_hc_doc_digitalizado_patient_id', ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('tenant_id', 'sistema_origen', 'referencia_externa', name='uq_hc_doc_digitalizado_origen')
    )
    op.create_index('ix_hc_documentos_digitalizados_tenant_id', 'hc_documentos_digitalizados', ['tenant_id'], unique=False)
    op.create_index('ix_hc_documentos_digitalizados_clinical_record_id', 'hc_documentos_digitalizados', ['clinical_record_id'], unique=False)


def downgrade() -> None:
    op.drop_index('ix_hc_documentos_digitalizados_clinical_record_id', table_name='hc_documentos_digitalizados')
    op.drop_index('ix_hc_documentos_digitalizados_tenant_id', table_name='hc_documentos_digitalizados')
    op.drop_table('hc_documentos_digitalizados')
