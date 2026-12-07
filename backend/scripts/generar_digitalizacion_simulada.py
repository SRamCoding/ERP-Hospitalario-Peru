"""Genera la salida simulada del sistema externo de digitalización de HC.

Escribe en data/digitalizacion_simulada/ un JSON por hoja escaneada, con el
formato que consume app/hospital/archivo_clinico/digitalizacion.py
(DocumentoExterno): texto OCR + imagen de la hoja en base64, identificados por
DNI/N.° de HC. Los datos de filiación salen de la BD real del hospital; el
contenido clínico es de ejemplo para la integración (hospital de pruebas).

Uso (desde backend/):
  venv/Scripts/python.exe -m scripts.generar_digitalizacion_simulada [his_hospital_reque] [DNI ...]
"""
import asyncio
import base64
import json
import random
import sys
from datetime import date
from io import BytesIO

from PIL import Image, ImageDraw, ImageFilter, ImageFont
from sqlalchemy import select

import main  # noqa: F401
from app.core.tenant_db import get_tenant_sessionmaker
from app.hospital.admision.models import ClinicalRecord, Patient
from app.hospital.archivo_clinico.digitalizacion import CARPETA_SIMULADA

DNIS_POR_DEFECTO = ["22345678", "42678913", "45781236"]
SEXO = {"M": "Masculino", "F": "Femenino"}


def fuente(tam, negrita=False):
    for nombre in (("arialbd.ttf" if negrita else "arial.ttf"), "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(nombre, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def hoja_escaneada(titulo, lineas, semilla):
    """Hoja A4 reducida con aspecto de escaneo: papel ligeramente gris,
    motas y una leve inclinación."""
    rnd = random.Random(semilla)
    ancho, alto = 1000, 1400
    img = Image.new("L", (ancho, alto), 246)
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, ancho - 40, alto - 40], outline=90, width=2)
    d.text((70, 70), "HISTORIA CLÍNICA - ARCHIVO FÍSICO", font=fuente(22, True), fill=40)
    d.text((70, 110), titulo, font=fuente(30, True), fill=20)
    d.line([70, 160, ancho - 70, 160], fill=80, width=2)
    y = 190
    for linea in lineas:
        d.text((70, y), linea, font=fuente(22), fill=30)
        y += 40
    for _ in range(900):
        x, yy = rnd.randrange(ancho), rnd.randrange(alto)
        d.point((x, yy), fill=rnd.randrange(150, 220))
    img = img.rotate(rnd.uniform(-0.9, 0.9), resample=Image.Resampling.BICUBIC, fillcolor=246)
    img = img.filter(ImageFilter.GaussianBlur(0.4))
    out = BytesIO()
    img.save(out, format="JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(out.getvalue()).decode("ascii")


def escribir(doc):
    ruta = CARPETA_SIMULADA / f"{doc['referencia_externa']}.json"
    ruta.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print("  ", ruta.name, "-", doc["tipo_documento"])


async def run(base, dnis):
    CARPETA_SIMULADA.mkdir(parents=True, exist_ok=True)
    async with get_tenant_sessionmaker(base)() as db:
        for dni in dnis:
            row = (await db.execute(select(Patient, ClinicalRecord.record_number).outerjoin(
                ClinicalRecord, ClinicalRecord.patient_id == Patient.id).where(Patient.dni == dni))).first()
            if not row:
                print("Sin paciente con DNI", dni)
                continue
            p, hc = row
            nombre = " ".join(filter(None, [p.last_name_paterno, p.last_name_materno, p.first_name, p.second_name]))
            print(nombre, "(DNI", dni, ")")
            filiacion = [
                f"Apellidos y nombres: {nombre}",
                f"DNI: {dni}        N.° HC: {hc or dni}",
                f"Fecha de nacimiento: {p.birth_date.strftime('%d/%m/%Y') if p.birth_date else '-'}",
                f"Sexo: {SEXO.get(p.gender, p.gender or '-')}",
                "Fecha de apertura de HC: 15/03/2019",
                "Observación: HC física digitalizada para archivo electrónico.",
            ]
            escribir({"referencia_externa": f"SIMDIG-{dni}-001", "identificador_paciente": dni,
                      "tipo_documento": "Hoja de filiación", "fecha_documento": "2019-03-15", "pagina": 1,
                      "texto": "HOJA DE FILIACIÓN\n" + "\n".join(filiacion),
                      "imagen_base64": hoja_escaneada("HOJA DE FILIACIÓN", filiacion, dni + "1")})
            evolucion = [
                "Fecha: 20/06/2022          Servicio: Medicina",
                "S: Paciente acude a control programado.",
                "O: Funciones vitales dentro de parámetros normales.",
                "A: Control de salud sin hallazgos relevantes.",
                "P: Control anual. Indicaciones generales.",
            ]
            escribir({"referencia_externa": f"SIMDIG-{dni}-002", "identificador_paciente": dni,
                      "tipo_documento": "Nota de evolución", "fecha_documento": "2022-06-20", "pagina": 2,
                      "texto": "NOTA DE EVOLUCIÓN\n" + "\n".join(evolucion),
                      "imagen_base64": hoja_escaneada("NOTA DE EVOLUCIÓN", evolucion, dni + "2")})


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "his_hospital_reque"
    asyncio.run(run(base, sys.argv[2:] or DNIS_POR_DEFECTO))
    print("Listo:", date.today())
