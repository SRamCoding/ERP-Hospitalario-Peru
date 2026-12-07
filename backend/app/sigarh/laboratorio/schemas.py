import uuid
from datetime import datetime
from decimal import Decimal
from typing import Annotated
from pydantic import BaseModel, Field, StringConstraints, field_serializer, model_validator

Dinero = Annotated[Decimal, Field(ge=0, max_digits=12, decimal_places=2, allow_inf_nan=False)]
HorasNoNegativas = Annotated[int, Field(ge=0)]
NombreRequerido = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True, max_length=255)]


def _rechazar_null_explicito(modelo: BaseModel, campos: tuple[str, ...]) -> None:
    """PATCH con `{"campo": null}` explícito no es lo mismo que omitir el
    campo (ver misma nota en config_financiera/schemas.py)."""
    for campo in campos:
        if campo in modelo.model_fields_set and getattr(modelo, campo) is None:
            raise ValueError(f"El campo '{campo}' no puede enviarse como null")


class ExamenLaboratorioCreate(BaseModel):
    codigo: str | None = None
    nombre: NombreRequerido
    categoria: str | None = None
    tipo_muestra: str | None = None
    unidad_medida: str | None = None
    tiempo_resultado_horas: HorasNoNegativas | None = None
    precio: Dinero = Decimal("0")
    valores_referencia: str | None = None
    requiere_ayuno: bool = False
    is_active: bool = True


class ExamenLaboratorioUpdate(BaseModel):
    codigo: str | None = None
    nombre: NombreRequerido | None = None
    categoria: str | None = None
    tipo_muestra: str | None = None
    unidad_medida: str | None = None
    tiempo_resultado_horas: HorasNoNegativas | None = None
    precio: Dinero | None = None
    valores_referencia: str | None = None
    requiere_ayuno: bool | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("nombre", "precio", "requiere_ayuno", "is_active"))
        return self


class ExamenLaboratorioResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    codigo: str | None
    nombre: str
    categoria: str | None
    tipo_muestra: str | None
    unidad_medida: str | None
    tiempo_resultado_horas: int | None
    precio: Decimal
    valores_referencia: str | None
    requiere_ayuno: bool
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

    @field_serializer("precio", when_used="json")
    def _precio_json(self, value):
        return float(value)