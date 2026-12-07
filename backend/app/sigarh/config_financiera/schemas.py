import uuid
from datetime import datetime
from decimal import Decimal
from typing import Annotated
from pydantic import BaseModel, Field, StringConstraints, field_serializer, model_validator

Dinero = Annotated[Decimal, Field(ge=0, max_digits=12, decimal_places=2, allow_inf_nan=False)]
NombreRequerido = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True, max_length=255)]


def _rechazar_null_explicito(modelo: BaseModel, campos: tuple[str, ...]) -> None:
    """PATCH con `{"campo": null}` explícito no es lo mismo que omitir el
    campo: `exclude_unset=True` en el servicio deja pasar ambos igual, y
    como la columna real es NOT NULL, el error terminaba dependiendo de
    que Postgres lo rechazara (o de un 500 crudo). Se distingue via
    `model_fields_set` -- solo bloquea si el cliente SI mandó el campo con
    valor null; omitirlo (no mandarlo) sigue funcionando normal."""
    for campo in campos:
        if campo in modelo.model_fields_set and getattr(modelo, campo) is None:
            raise ValueError(f"El campo '{campo}' no puede enviarse como null")


# ─── Plan Seguro ──────────────────────────────────────────────────────────────

class PlanSeguroCreate(BaseModel):
    nombre: NombreRequerido
    codigo: str | None = None
    precio_referencia: Dinero | None = None
    detalle_cobertura: str | None = None
    is_active: bool = True


class PlanSeguroResponse(PlanSeguroCreate):
    id: uuid.UUID
    seguro_id: uuid.UUID
    created_at: datetime

    model_config = {"from_attributes": True}

    @field_serializer("precio_referencia", when_used="json")
    def _precio_referencia_json(self, value):
        return float(value) if value is not None else None


# ─── Seguro ───────────────────────────────────────────────────────────────────

class SeguroCreate(BaseModel):
    nombre: NombreRequerido
    codigo: str | None = None
    tipo_entidad: str | None = None
    requiere_fua: bool = False
    notas: str | None = None
    is_active: bool = True
    planes: list[PlanSeguroCreate] = []


class SeguroUpdate(BaseModel):
    nombre: NombreRequerido | None = None
    codigo: str | None = None
    tipo_entidad: str | None = None
    requiere_fua: bool | None = None
    notas: str | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("nombre", "requiere_fua", "is_active"))
        return self


class SeguroResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    nombre: str
    codigo: str | None
    tipo_entidad: str | None
    requiere_fua: bool
    notas: str | None
    is_active: bool
    planes: list[PlanSeguroResponse] = []
    created_at: datetime

    model_config = {"from_attributes": True}


class SeguroListItem(BaseModel):
    id: uuid.UUID
    nombre: str
    codigo: str | None
    tipo_entidad: str | None
    requiere_fua: bool
    is_active: bool

    model_config = {"from_attributes": True}


# ─── Caja ─────────────────────────────────────────────────────────────────────

class CajaCreate(BaseModel):
    nombre: NombreRequerido
    codigo: str | None = None
    cajero_id: uuid.UUID | None = None
    ubicacion: str | None = None
    descripcion: str | None = None
    estado: str = "cerrada"
    monto_apertura: Dinero = Decimal("0")
    is_active: bool = True


class CajaUpdate(BaseModel):
    nombre: NombreRequerido | None = None
    codigo: str | None = None
    cajero_id: uuid.UUID | None = None
    ubicacion: str | None = None
    descripcion: str | None = None
    estado: str | None = None
    monto_apertura: Dinero | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("nombre", "estado", "monto_apertura", "is_active"))
        return self


class CajaResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    nombre: str
    codigo: str | None
    cajero_id: uuid.UUID | None
    cajero_nombre: str | None = None
    ubicacion: str | None
    descripcion: str | None
    estado: str
    monto_apertura: Decimal
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

    @field_serializer("monto_apertura", when_used="json")
    def _monto_apertura_json(self, value):
        return float(value)


# ─── Tarifario ────────────────────────────────────────────────────────────────

class TarifarioCreate(BaseModel):
    codigo: str | None = None
    descripcion_servicio: NombreRequerido
    tipo_servicio: str | None = None
    especialidad_id: uuid.UUID | None = None
    seguro_id: uuid.UUID | None = None
    precio: Dinero = Decimal("0")
    is_active: bool = True


class TarifarioUpdate(BaseModel):
    codigo: str | None = None
    descripcion_servicio: NombreRequerido | None = None
    tipo_servicio: str | None = None
    especialidad_id: uuid.UUID | None = None
    seguro_id: uuid.UUID | None = None
    precio: Dinero | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("descripcion_servicio", "precio", "is_active"))
        return self


class TarifarioResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    codigo: str | None
    descripcion_servicio: str
    tipo_servicio: str | None
    especialidad_id: uuid.UUID | None
    seguro_id: uuid.UUID | None
    seguro_nombre: str | None = None
    precio: Decimal
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

    @field_serializer("precio", when_used="json")
    def _precio_json(self, value):
        return float(value)
