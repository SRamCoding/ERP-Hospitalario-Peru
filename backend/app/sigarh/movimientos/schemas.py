import uuid
from datetime import datetime, date
from pydantic import BaseModel, field_validator, model_validator

from app.core.timezone import hoy_lima

# Licencias y "Justificación y Vacaciones" comparten la tabla sigarh_justificaciones
# (modelo RRHH). Estos submódulos usan directamente los schemas de RRHH.
from app.sigarh.rrhh.schemas import (  # noqa: F401
    JustificacionCreate, JustificacionUpdate, JustificacionResponse, JustificacionDecision,
)


def _limpiar(v):
    if v is None:
        return None
    v = str(v).strip()
    return v or None


def _rechazar_null_explicito(modelo: BaseModel, campos: tuple[str, ...]) -> None:
    """PATCH con `{"campo": null}` explícito no es lo mismo que omitir el
    campo (ver misma nota en config_financiera/schemas.py)."""
    for campo in campos:
        if campo in modelo.model_fields_set and getattr(modelo, campo) is None:
            raise ValueError(f"El campo '{campo}' no puede enviarse como null")


# ─── Cambio de Turno ──────────────────────────────────────────────────────────

class CambioTurnoBase(BaseModel):
    servicio_id: uuid.UUID | None = None
    numero_documento: str | None = None
    solicitante_id: uuid.UUID
    fecha_original: date
    modalidad_solicitante: str | None = None
    aceptante_id: uuid.UUID
    fecha_reemplazo: date
    modalidad_aceptante: str | None = None


class CambioTurnoCreate(CambioTurnoBase):
    # Reglas de CREACIÓN. No van en la base porque la respuesta también
    # devuelve solicitudes antiguas: "fecha original no puede ser pasada"
    # rompía el listado apenas una solicitud quedaba en el pasado.
    @field_validator("numero_documento")
    @classmethod
    def _v_doc(cls, v):
        v = _limpiar(v)
        if v is not None and len(v) > 50:
            raise ValueError("El N° de documento no debe superar 50 caracteres")
        return v

    @model_validator(mode="after")
    def _v_reglas(self):
        if self.solicitante_id == self.aceptante_id:
            raise ValueError("El solicitante y el aceptante deben ser personas distintas")
        if self.fecha_original == self.fecha_reemplazo:
            raise ValueError("La fecha original y la de reemplazo deben ser diferentes")
        if self.fecha_original and self.fecha_original < hoy_lima():
            raise ValueError("La fecha original no puede ser una fecha pasada")
        return self


class CambioTurnoResponse(BaseModel):
    """No hereda de CambioTurnoCreate a proposito: sus validadores (fechas
    distintas, fecha_original no en el pasado) son reglas de ENTRADA para una
    solicitud nueva, no del historial -- un registro antiguo real rompia la
    respuesta de listado al pasar por esas mismas reglas."""
    id: uuid.UUID
    tenant_id: uuid.UUID
    servicio_id: uuid.UUID | None = None
    numero_documento: str | None = None
    solicitante_id: uuid.UUID
    fecha_original: date
    modalidad_solicitante: str | None = None
    aceptante_id: uuid.UUID | None = None
    fecha_reemplazo: date
    modalidad_aceptante: str | None = None
    estado: str
    solicitante_nombre: str | None = None
    solicitante_dni: str | None = None
    aceptante_nombre: str | None = None
    aceptante_dni: str | None = None
    servicio_nombre: str | None = None
    registrado_por: str | None = None
    revisado_por: str | None = None
    revisado_at: datetime | None = None
    motivo_rechazo: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Papeletas ────────────────────────────────────────────────────────────────

_MOTIVOS_PAPELETA = {"asuntos_particulares", "comision", "salud", "tramite_personal", "otro"}


class PapeletaCreate(BaseModel):
    empleado_id: uuid.UUID
    motivo: str
    numero_documento: str | None = None
    fecha_tramite: date | None = None
    documento_url: str | None = None
    detalle: str | None = None

    @field_validator("motivo")
    @classmethod
    def _v_motivo(cls, v):
        v = (_limpiar(v) or "").lower().replace(" ", "_")
        if v not in _MOTIVOS_PAPELETA:
            raise ValueError("Motivo inválido. Opciones: asuntos_particulares, comision, salud, tramite_personal, otro")
        return v

    @field_validator("numero_documento")
    @classmethod
    def _v_doc(cls, v):
        v = _limpiar(v)
        if v is not None and len(v) > 50:
            raise ValueError("El N° de documento no debe superar 50 caracteres")
        return v

    @field_validator("detalle")
    @classmethod
    def _v_detalle(cls, v):
        v = _limpiar(v)
        if v is not None and len(v) > 500:
            raise ValueError("El detalle no debe superar 500 caracteres")
        return v

    @model_validator(mode="after")
    def _v_salud(self):
        if self.motivo == "salud" and not self.documento_url:
            raise ValueError("Para el motivo 'Salud' es obligatorio adjuntar el documento sustentatorio")
        return self


class PapeletaUpdate(BaseModel):
    """Campos editables de una papeleta ya creada. Deliberadamente NO incluye
    empleado_id, estado, registrado_por ni created_at -- la autoria y el
    estado son responsabilidad del servidor (ver actualizar_papeleta),
    nunca del cliente."""
    motivo: str | None = None
    numero_documento: str | None = None
    fecha_tramite: date | None = None
    documento_url: str | None = None
    detalle: str | None = None

    @field_validator("motivo")
    @classmethod
    def _v_motivo(cls, v):
        if v is None:
            return None
        v = (_limpiar(v) or "").lower().replace(" ", "_")
        if v not in _MOTIVOS_PAPELETA:
            raise ValueError("Motivo inválido. Opciones: asuntos_particulares, comision, salud, tramite_personal, otro")
        return v

    @field_validator("numero_documento")
    @classmethod
    def _v_doc(cls, v):
        v = _limpiar(v)
        if v is not None and len(v) > 50:
            raise ValueError("El N° de documento no debe superar 50 caracteres")
        return v

    @field_validator("detalle")
    @classmethod
    def _v_detalle(cls, v):
        v = _limpiar(v)
        if v is not None and len(v) > 500:
            raise ValueError("El detalle no debe superar 500 caracteres")
        return v

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("fecha_tramite",))
        return self


class PapeletaResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    empleado_id: uuid.UUID
    empleado_nombre: str | None = None
    empleado_cargo: str | None = None
    motivo: str | None
    numero_documento: str | None
    fecha_tramite: date
    documento_url: str | None
    detalle: str | None
    estado: str
    hora_salida: str | None
    hora_retorno: str | None
    registrado_por: str | None
    revisado_por: str | None
    revisado_at: datetime | None
    motivo_rechazo: str | None
    created_at: datetime

    model_config = {"from_attributes": True}
