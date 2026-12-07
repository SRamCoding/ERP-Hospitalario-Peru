import uuid
from datetime import datetime, date
from pydantic import BaseModel, field_validator

_TIPOS_RACION = {"DESAYUNO", "ALMUERZO", "CENA", "REFRIGERIO"}


def _v_dni(v: str) -> str:
    v = (v or "").strip()
    if not v.isdigit() or len(v) != 8:
        raise ValueError("El DNI debe tener 8 dígitos")
    return v


def _v_no_vacio(v: str, etiqueta: str, largo_max: int | None = None) -> str:
    v = (v or "").strip()
    if not v:
        raise ValueError(f"{etiqueta} no puede estar vacío")
    if largo_max is not None and len(v) > largo_max:
        raise ValueError(f"{etiqueta} no debe superar {largo_max} caracteres")
    return v


def _v_tipo_racion(v: str) -> str:
    v = (v or "").strip().upper()
    if v not in _TIPOS_RACION:
        raise ValueError(f"Tipo de ración inválido. Opciones: {', '.join(sorted(_TIPOS_RACION))}")
    return v


# ─── Racion Nutricion ─────────────────────────────────────────────────────────

class RacionNutricionCreate(BaseModel):
    """No incluye entregado a proposito, mismo motivo que RacionNutricionUpdate:
    marcar la entrega exige el permiso sigarh_nutricion.entrega, distinto del
    permiso sigarh_nutricion.raciones que gatea la creacion -- antes se podia
    crear una racion ya marcada como entregada sin pasar por ese permiso."""
    dni: str
    nombre_completo: str
    dependencia: str
    tipo_racion: str
    fecha: date
    observacion: str | None = None

    @field_validator("dni")
    @classmethod
    def _dni(cls, v):
        return _v_dni(v)

    @field_validator("nombre_completo")
    @classmethod
    def _nombre(cls, v):
        return _v_no_vacio(v, "El nombre completo", largo_max=255)

    @field_validator("dependencia")
    @classmethod
    def _dependencia(cls, v):
        return _v_no_vacio(v, "La dependencia", largo_max=255)

    @field_validator("tipo_racion")
    @classmethod
    def _tipo(cls, v):
        return _v_tipo_racion(v)


class RacionNutricionUpdate(BaseModel):
    """No incluye entregado/fecha_entrega a proposito: marcar la entrega
    exige el permiso sigarh_nutricion.entrega (ver POST /raciones/{id}/entregar),
    distinto del permiso sigarh_nutricion.raciones que gatea este PATCH -- antes
    cualquiera con acceso de solo registro podia marcar raciones como
    entregadas sin tener el permiso de entrega."""
    observacion: str | None = None


class RacionNutricionResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    dni: str
    nombre_completo: str
    dependencia: str
    tipo_racion: str
    fecha: date
    entregado: bool
    fecha_entrega: datetime | None
    observacion: str | None
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Buscar Racion por DNI ────────────────────────────────────────────────────

class BuscarRacionRequest(BaseModel):
    dni: str
    fecha: date

    @field_validator("dni")
    @classmethod
    def _dni(cls, v):
        return _v_dni(v)


# ─── Reporte Nutricion ────────────────────────────────────────────────────────

class ReporteNutricionRequest(BaseModel):
    opcion: str = "POR DEPENDENCIA Y/O SERVICIO"
    dependencia: str = "TODAS"
    fecha: str  # MM/YYYY


# ─── Cambio Turno Nutricion ───────────────────────────────────────────────────

class CambioTurnoNutricionCreate(BaseModel):
    fecha: date
    turno_saliente: str
    turno_entrante: str
    observaciones: str | None = None
    raciones_entregadas: int | None = None

    @field_validator("turno_saliente")
    @classmethod
    def _turno_saliente(cls, v):
        return _v_no_vacio(v, "El turno saliente", largo_max=100)

    @field_validator("turno_entrante")
    @classmethod
    def _turno_entrante(cls, v):
        return _v_no_vacio(v, "El turno entrante", largo_max=100)


class CambioTurnoNutricionResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    fecha: date
    turno_saliente: str
    turno_entrante: str
    observaciones: str | None
    raciones_entregadas: int | None
    created_at: datetime

    model_config = {"from_attributes": True}