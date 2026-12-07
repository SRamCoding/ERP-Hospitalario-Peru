# backend/app/sigarh/notificaciones/models.py
import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, Text, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base


class NotificacionSigarh(Base):
    """Notificaciones del panel SIGARH (campana del header). Vive en la BD
    FISICA de cada hospital (igual que el resto de datos de SIGARH -- ver
    get_db()/_bd_fisica_sigarh en app/core/database.py). El contenido es
    compartido (se genera por eventos del sistema, no dirigido a alguien en
    particular), pero el estado de lectura es personal -- ver
    NotificacionSigarhLectura. Antes `is_read` vivia en esta misma fila y
    era compartido: si un usuario la marcaba leida, desaparecia para TODO
    el personal del hospital."""
    __tablename__ = "notificaciones_sigarh"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    titulo: Mapped[str] = mapped_column(String(255))
    cuerpo: Mapped[str | None] = mapped_column(Text, nullable=True)
    nivel: Mapped[str] = mapped_column(String(20), default="info")  # info, exito, alerta, error
    link: Mapped[str | None] = mapped_column(String(500), nullable=True)
    # Codigo de submodulo SIGARH al que pertenece el evento (ej.
    # "sigarh_roles_pendientes.bandeja"). NULL = notificacion general,
    # visible para cualquier cuenta SIGARH (compatibilidad con filas viejas
    # y eventos sin modulo especifico). Se usa para no exponer contenido
    # (ej. motivo de rechazo) de un modulo al que el destinatario no tiene
    # acceso -- ver listar_notificaciones()/contar_no_leidas().
    modulo: Mapped[str | None] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class NotificacionSigarhLectura(Base):
    """Marca de lectura de una notificacion por un usuario especifico. Su
    sola existencia (notificacion_id, usuario_id) significa "este usuario
    ya la leyo" -- no hay columna booleana que compartir entre usuarios."""
    __tablename__ = "notificaciones_sigarh_lecturas"
    __table_args__ = (UniqueConstraint("notificacion_id", "usuario_id"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    notificacion_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("notificaciones_sigarh.id", ondelete="CASCADE"), index=True
    )
    usuario_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True)
    leida_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
