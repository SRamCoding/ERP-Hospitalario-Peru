"""Modelos compartidos con Gestión de Pacientes; no duplicar tablas.
El aislamiento se obtiene mediante ClinicalRecord.patient_id -> Patient.tenant_id.
"""
import uuid
from datetime import date, datetime
from sqlalchemy import String, Date, DateTime, Integer, Text, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base
from app.hospital.admision.models import ClinicalRecord, ClinicalRecordMovement

__all__ = ["ClinicalRecord", "ClinicalRecordMovement", "HCDocumentoDigitalizado"]


class HCDocumentoDigitalizado(Base):
    """Página/fragmento de la HC física digitalizada por un sistema externo de
    escaneo: la imagen escaneada y el texto reconocido (OCR). Se asocia a la HC
    por el DNI o N.° de HC que envía el sistema origen, y nunca se sobrescribe:
    (sistema_origen, referencia_externa) evita importar dos veces el mismo
    documento y el hash deja evidencia de lo recibido."""
    __tablename__ = "hc_documentos_digitalizados"
    __table_args__ = (UniqueConstraint("tenant_id", "sistema_origen", "referencia_externa",
                                       name="uq_hc_doc_digitalizado_origen"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    clinical_record_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("clinical_records.id", ondelete="RESTRICT"), index=True)
    patient_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("patients.id", ondelete="RESTRICT"))
    sistema_origen: Mapped[str] = mapped_column(String(100))
    referencia_externa: Mapped[str] = mapped_column(String(120))
    identificador_paciente: Mapped[str] = mapped_column(String(64))
    tipo_documento: Mapped[str] = mapped_column(String(120))
    fecha_documento: Mapped[date | None] = mapped_column(Date, nullable=True)
    pagina: Mapped[int | None] = mapped_column(Integer, nullable=True)
    texto: Mapped[str] = mapped_column(Text)
    imagen: Mapped[str | None] = mapped_column(Text, nullable=True)  # data:image/png;base64
    sha256: Mapped[str] = mapped_column(String(64))
    importado_por: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
