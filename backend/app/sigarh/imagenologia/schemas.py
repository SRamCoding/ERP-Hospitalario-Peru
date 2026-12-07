import uuid
from datetime import datetime
from decimal import Decimal
from typing import Annotated
from pydantic import BaseModel, Field, StringConstraints, field_serializer, model_validator

Dinero = Annotated[Decimal, Field(ge=0, max_digits=12, decimal_places=2, allow_inf_nan=False)]
MinutosNoNegativos = Annotated[int, Field(ge=0)]
NombreRequerido = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True, max_length=255)]


def _rechazar_null_explicito(modelo: BaseModel, campos: tuple[str, ...]) -> None:
    """PATCH con `{"campo": null}` explícito no es lo mismo que omitir el
    campo (ver misma nota en config_financiera/schemas.py)."""
    for campo in campos:
        if campo in modelo.model_fields_set and getattr(modelo, campo) is None:
            raise ValueError(f"El campo '{campo}' no puede enviarse como null")


class ExamenImagenologiaCreate(BaseModel):
    modalidad: NombreRequerido
    codigo: str | None = None
    nombre: NombreRequerido
    parte_cuerpo: str | None = None
    duracion_min: MinutosNoNegativos = 30
    precio: Dinero = Decimal("0")
    requiere_contraste: bool = False
    preparacion: str | None = None
    is_active: bool = True


class ExamenImagenologiaUpdate(BaseModel):
    modalidad: NombreRequerido | None = None
    codigo: str | None = None
    nombre: NombreRequerido | None = None
    parte_cuerpo: str | None = None
    duracion_min: MinutosNoNegativos | None = None
    precio: Dinero | None = None
    requiere_contraste: bool | None = None
    preparacion: str | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def _v_no_nulos(self):
        _rechazar_null_explicito(self, ("modalidad", "nombre", "duracion_min", "precio", "requiere_contraste", "is_active"))
        return self


class ExamenImagenologiaResponse(BaseModel):
    id: uuid.UUID
    tenant_id: uuid.UUID
    modalidad: str
    codigo: str | None
    nombre: str
    parte_cuerpo: str | None
    duracion_min: int
    precio: Decimal
    requiere_contraste: bool
    preparacion: str | None
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

    @field_serializer("precio", when_used="json")
    def _precio_json(self, value):
        return float(value)