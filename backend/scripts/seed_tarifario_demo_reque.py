"""Tarifario de DEMOSTRACIÓN para el Hospital Reque (pruebas / presentación).

Precios REFERENCIALES, no oficiales: el tarifario real lo aprueba el hospital.
- Tarifas de consulta externa y emergencia (general, Medicina Interna, SIS
  sin costo al paciente, SOAT), que son las que Caja aplica al cobrar.
- Algunos procedimientos y el día-cama, solo como catálogo de servicios.
- Precio de los 3 estudios de imágenes del flujo Paxera (catálogo SIGARH).
- N.° de cuenta para las 3 citas del 25/09/2026 (creadas antes de que las
  citas lo generaran solas), para poder cobrarlas en Caja.
Idempotente: identifica cada tarifa por su código.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_tarifario_demo_reque
"""
import asyncio
from datetime import date

from sqlalchemy import select

from app.core.tenant_db import get_tenant_sessionmaker
from app.hospital.admision.models import Patient
from app.hospital.consulta_externa.models import Cita, ProgramacionMedica
from app.hospital.consulta_externa.service import _numero_cuenta_cita
from app.sigarh.config_financiera.models import Seguro, Tarifario
from app.sigarh.imagenologia.models import ExamenImagenologia
from app.sigarh.rrhh.models import Especialidad
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

# (código, descripción, tipo, especialidad, seguro (código), precio S/)
TARIFAS = [
    ("TAR-CE-001", "Consulta externa - tarifa general", "CONSULTA_EXTERNA", None, None, 15.00),
    ("TAR-CE-002", "Consulta externa - Medicina Interna", "CONSULTA_EXTERNA", "MEDICINA INTERNA", None, 20.00),
    ("TAR-CE-003", "Consulta externa - asegurado SIS", "CONSULTA_EXTERNA", None, "SIS", 0.00),
    ("TAR-EM-001", "Atención de emergencia - tarifa general", "EMERGENCIA", None, None, 30.00),
    ("TAR-EM-002", "Atención de emergencia - asegurado SIS", "EMERGENCIA", None, "SIS", 0.00),
    ("TAR-EM-003", "Atención de emergencia - cobertura SOAT", "EMERGENCIA", None, "SOAT", 60.00),
    ("TAR-PR-001", "Aplicación de inyectable", "PROCEDIMIENTO", None, None, 5.00),
    ("TAR-PR-002", "Nebulización", "PROCEDIMIENTO", None, None, 8.00),
    ("TAR-PR-003", "Curación simple", "PROCEDIMIENTO", None, None, 10.00),
    ("TAR-HO-001", "Hospitalización - día cama", "HOSPITALIZACION", None, None, 40.00),
]
PRECIOS_IMAGEN = {
    "RADIOGRAFÍA DE TÓRAX": 35.00,
    "TOMOGRAFÍA DE CRÁNEO": 180.00,
    "RESONANCIA MAGNÉTICA DE CEREBRO": 450.00,
}
DNIS_FLUJO = ["22345678", "42678913", "45781236"]


async def run():
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        seguros = {s.codigo: s.id for s in (await db.scalars(select(Seguro).where(Seguro.tenant_id == TID))).all()}
        especialidades = {e.nombre: e.id for e in (await db.scalars(select(Especialidad).where(Especialidad.tenant_id == TID))).all()}
        for codigo, desc, tipo, esp, seg, precio in TARIFAS:
            t = await db.scalar(select(Tarifario).where(Tarifario.tenant_id == TID, Tarifario.codigo == codigo))
            if not t:
                t = Tarifario(tenant_id=TID, codigo=codigo)
                db.add(t)
            t.descripcion_servicio, t.tipo_servicio, t.precio, t.is_active = desc, tipo, precio, True
            t.especialidad_id = especialidades[esp] if esp else None
            t.seguro_id = seguros[seg] if seg else None
            print(f"  {codigo}  {desc:45} S/ {precio:7.2f}")
        for nombre, precio in PRECIOS_IMAGEN.items():
            ex = await db.scalar(select(ExamenImagenologia).where(ExamenImagenologia.tenant_id == TID, ExamenImagenologia.nombre == nombre))
            if ex:
                ex.precio = precio
                print(f"  Imagen   {nombre:45} S/ {precio:7.2f}")
        await db.commit()

        for dni in DNIS_FLUJO:
            cita = await db.scalar(select(Cita).join(ProgramacionMedica).join(Patient, Patient.id == Cita.patient_id).where(
                Cita.tenant_id == TID, Patient.dni == dni, ProgramacionMedica.fecha == date(2026, 9, 25)))
            if cita and not cita.numero_cuenta:
                cita.numero_cuenta = await _numero_cuenta_cita(db, TID)
            if cita:
                print(f"  Cuenta   cita 25/09 DNI {dni}: {cita.numero_cuenta}")
        await db.commit()


if __name__ == "__main__":
    asyncio.run(run())
