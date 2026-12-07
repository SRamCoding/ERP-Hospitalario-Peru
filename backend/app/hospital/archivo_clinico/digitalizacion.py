"""Conector con el sistema externo que escanea las HC físicas.

El sistema de escaneo entrega, por paciente, documentos con el texto reconocido
(OCR) y el fragmento de imagen escaneada, identificados por DNI o N.° de HC.
Aquí solo vive el "cómo se obtienen"; qué se guarda y cómo se valida la
identidad del paciente está en service.py, y no cambia al pasar al proveedor real.

Conectores:
- "simulado": lee archivos JSON de data/digitalizacion_simulada/ (uno por
  documento, mismo formato que DocumentoExterno). Sirve para demostrar el flujo
  mientras no exista la API del proveedor.
"""
import json
from datetime import date
from pathlib import Path

from fastapi import HTTPException
from pydantic import BaseModel, ConfigDict, Field

from app.core.config import settings

CARPETA_SIMULADA = Path(__file__).resolve().parents[3] / "data" / "digitalizacion_simulada"


class DocumentoExterno(BaseModel):
    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)
    referencia_externa: str = Field(min_length=1, max_length=120)
    identificador_paciente: str = Field(min_length=1, max_length=64)  # DNI o N.° de HC
    tipo_documento: str = Field(min_length=1, max_length=120)
    fecha_documento: date | None = None
    pagina: int | None = Field(default=None, ge=1, le=10000)
    texto: str = Field(min_length=1, max_length=200_000)
    imagen_base64: str | None = None  # data:image/png|jpeg|webp;base64,...


class ConectorSimulado:
    nombre = "SIMULADOR_DIGITALIZACION"

    async def buscar(self, identificadores: set[str]) -> list[DocumentoExterno]:
        documentos = []
        for archivo in sorted(CARPETA_SIMULADA.glob("*.json")):
            doc = DocumentoExterno.model_validate(json.loads(archivo.read_text(encoding="utf-8")))
            if doc.identificador_paciente in identificadores:
                documentos.append(doc)
        return documentos


def conector():
    if settings.DIGITALIZACION_CONECTOR == "simulado":
        return ConectorSimulado()
    raise HTTPException(503, "El conector de digitalización configurado no está disponible")
