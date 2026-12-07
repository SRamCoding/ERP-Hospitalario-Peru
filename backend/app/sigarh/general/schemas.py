import uuid
from datetime import datetime, date
from decimal import Decimal
from typing import Annotated
from pydantic import BaseModel, Field, StringConstraints, field_serializer, model_validator

Dinero = Annotated[Decimal, Field(ge=0, max_digits=12, decimal_places=2, allow_inf_nan=False)]
NombreRequerido = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True, max_length=255)]


def _rechazar_null_explicito(modelo: BaseModel, campos: tuple[str, ...]) -> None:
    """PATCH con `{"campo": null}` explícito no es lo mismo que omitir el
    campo (ver misma nota en config_financiera/schemas.py)."""
    for campo in campos:
        if campo in modelo.model_fields_set and getattr(modelo, campo) is None:
            raise ValueError(f"El campo '{campo}' no puede enviarse como null")


# ─── CIE-10 ───────────────────────────────────────────────────────────────────

class DiagnosticoCIE10Create(BaseModel):
    capitulo: str | None = None
    grupo: str | None = None
    categoria: str | None = None
    codigo_cie10: str
    codigo_cie9: str | None = None
    descripcion: str
    vigencia_desde: date | None = None
    vigencia_hasta: date | None = None
    sexo: str = "ambos"
    edad_minima: int | None = None
    edad_maxima: int | None = None
    morbilidad: bool = False
    intrahospitalario: bool = False
    gestacion: bool = False
    is_active: bool = True


class DiagnosticoCIE10Update(BaseModel):
    capitulo: str | None = None
    grupo: str | None = None
    categoria: str | None = None
    codigo_cie9: str | None = None
    descripcion: str | None = None
    vigencia_desde: date | None = None
    vigencia_hasta: date | None = None
    sexo: str | None = None
    edad_minima: int | None = None
    edad_maxima: int | None = None
    morbilidad: bool | None = None
    intrahospitalario: bool | None = None
    gestacion: bool | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("descripcion", "sexo", "morbilidad", "intrahospitalario", "gestacion", "is_active"))
        return self


class DiagnosticoCIE10Response(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    capitulo: str | None
    grupo: str | None
    categoria: str | None
    codigo_cie10: str
    codigo_cie9: str | None
    descripcion: str
    vigencia_desde: date | None
    vigencia_hasta: date | None
    sexo: str
    edad_minima: int | None
    edad_maxima: int | None
    morbilidad: bool
    intrahospitalario: bool
    gestacion: bool
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Paquete Item ─────────────────────────────────────────────────────────────

class PaqueteItemCreate(BaseModel):
    medicamento_id: uuid.UUID | None = None
    cantidad: Annotated[int, Field(gt=0)] = 1


class PaqueteItemResponse(PaqueteItemCreate):
    id: uuid.UUID
    paquete_id: uuid.UUID
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Paquete ──────────────────────────────────────────────────────────────────

class PaqueteCreate(BaseModel):
    codigo: str | None = None
    nombre: NombreRequerido
    punto_carga: str | None = None
    especialidad_id: uuid.UUID | None = None
    descripcion: str | None = None
    precio_total: Dinero = Decimal("0")
    is_active: bool = True
    items: list[PaqueteItemCreate] = []


class PaqueteUpdate(BaseModel):
    model_config = {"extra": "forbid"}
    items: list[PaqueteItemCreate] | None = None
    codigo: str | None = None
    nombre: NombreRequerido | None = None
    punto_carga: str | None = None
    especialidad_id: uuid.UUID | None = None
    descripcion: str | None = None
    precio_total: Dinero | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("nombre", "precio_total", "is_active", "items"))
        return self


class PaqueteResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    codigo: str | None
    nombre: str
    punto_carga: str | None
    especialidad_id: uuid.UUID | None
    descripcion: str | None
    precio_total: Decimal
    is_active: bool
    items: list[PaqueteItemResponse] = []
    created_at: datetime

    model_config = {"from_attributes": True}

    @field_serializer("precio_total", when_used="json")
    def _precio_total_json(self, value):
        return float(value)


# ─── Tiempo Procedimiento ─────────────────────────────────────────────────────

class TiempoProcedimientoCreate(BaseModel):
    codigo: str | None = None
    nombre: NombreRequerido
    especialidad_id: uuid.UUID | None = None
    duracion_minutos: Annotated[int, Field(ge=0)] = 30
    is_active: bool = True


class TiempoProcedimientoUpdate(BaseModel):
    codigo: str | None = None
    nombre: NombreRequerido | None = None
    especialidad_id: uuid.UUID | None = None
    duracion_minutos: Annotated[int, Field(ge=0)] | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("nombre", "duracion_minutos", "is_active"))
        return self


class TiempoProcedimientoResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    codigo: str | None
    nombre: str
    especialidad_id: uuid.UUID | None
    duracion_minutos: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class DiagnosticoCIE10Page(BaseModel):
    items: list[DiagnosticoCIE10Response]
    total: int
    page: int
    page_size: int
    pages: int
