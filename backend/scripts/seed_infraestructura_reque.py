"""SIGARH > Infraestructura del Hospital Reque (solo Reque): Catálogos y Consultorios.

Catálogos: los valores de cada categoría son los MISMOS códigos que usa el
sistema (estados de cita, formas de pago de Caja, prioridades de triaje, estados
de cama, destinos de atención, tipos de diagnóstico P/D/R de la NTS 139, etc.),
para que el catálogo describa lo que la aplicación realmente registra.
- tipos_cama lo usa SIGARH > Camas (incluye "GENERAL", valor de las camas actuales).
- tipos_grupo_ocupacional lo usa Mantenimiento > Grupos ocupacionales (los grupos en
  uso están protegidos por la BD, así que su tipo se asigna desde esa pantalla).

Consultorios: uno o más por especialidad con médicos en el hospital, con piso,
capacidad y equipamiento básico. El consultorio que existía se renombra con
nomenclatura institucional.

Idempotente (catálogo por categoría+código; consultorios por nombre).
Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_infraestructura_reque
"""
import asyncio

from sqlalchemy import select

import main  # noqa: F401
from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.infraestructura.models import Catalogo, Consultorio
from app.sigarh.infraestructura_hosp.models import Piso
from app.sigarh.rrhh.models import Especialidad
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

CATALOGO = {
    "tipos_documento": [("DNI", "Documento Nacional de Identidad"), ("CE", "Carné de Extranjería"), ("PASAPORTE", "Pasaporte")],
    "tipos_servicio": [("CONSULTA_EXTERNA", "Consulta externa"), ("EMERGENCIA", "Emergencia"), ("HOSPITALIZACION", "Hospitalización"),
                       ("APOYO_DIAGNOSTICO", "Apoyo al diagnóstico")],
    "modalidades_atencion": [("PRESENCIAL", "Presencial"), ("VIRTUAL", "Virtual (telesalud)")],
    "estados_cita": [("separada", "Separada"), ("confirmada", "Confirmada"), ("atendida", "Atendida"),
                     ("cancelada", "Cancelada"), ("no_asistio", "No asistió")],
    "tipos_diagnostico": [("P", "Presuntivo"), ("D", "Definitivo"), ("R", "Repetitivo")],
    "tipos_alta": [("ALTA_MEDICA", "Alta médica"), ("ALTA_VOLUNTARIA", "Retiro voluntario"), ("REFERENCIA", "Referido a otra IPRESS"),
                   ("FALLECIDO", "Fallecido")],
    "procedencia_emergencia": [("DOMICILIO", "Domicilio"), ("VIA_PUBLICA", "Vía pública"), ("CENTRO_LABORAL", "Centro laboral"),
                               ("REFERIDO", "Referido de otra IPRESS"), ("OTRO", "Otro")],
    "tipos_grupo_ocupacional": [("ASISTENCIAL", "Asistencial"), ("ADMINISTRATIVO", "Administrativo")],
    "metodos_pago": [("EFECTIVO", "Efectivo"), ("TARJETA", "Tarjeta"), ("TRANSFERENCIA", "Transferencia"), ("SEGURO", "Seguro")],
    "estados_emergencia": [("admitido", "Admitido"), ("en_triaje", "En triaje"), ("en_atencion", "En atención"), ("atendido", "Atendido")],
    "estados_comprobante": [("registrado", "Registrado"), ("anulado", "Anulado")],
    "destino_atencion": [("ALTA", "Alta / domicilio"), ("HOSPITALIZACION", "Hospitalización"), ("REFERENCIA", "Referencia")],
    "tipos_comprobante": [("BOLETA", "Boleta de venta"), ("FACTURA", "Factura"), ("TICKET", "Ticket")],
    "tipos_cama": [("GENERAL", "GENERAL"), ("UCI", "UCI"), ("CUIDADOS_INTERMEDIOS", "CUIDADOS INTERMEDIOS"), ("PEDIATRICA", "PEDIÁTRICA"),
                   ("NEONATAL", "NEONATAL (CUNA)"), ("OBSTETRICA", "OBSTÉTRICA"), ("AISLAMIENTO", "AISLAMIENTO")],
    "tipos_cupo_cita": [("NUEVO", "Paciente nuevo"), ("CONTINUADOR", "Paciente continuador"), ("REFERIDO", "Paciente referido"),
                        ("ADICIONAL", "Cupo adicional")],
    "puntos_llamado": [("ADM-V1", "Admisión - Ventanilla 1"), ("ADM-V2", "Admisión - Ventanilla 2"), ("TRIAJE", "Triaje"),
                       ("CAJA-01", "Caja 01"), ("FARMACIA", "Farmacia"), ("LABORATORIO", "Laboratorio - toma de muestras"),
                       ("IMAGENES", "Imágenes")],
}

EQUIPO_BASE = "Escritorio, computadora con acceso a HC electrónica, camilla de examen, tensiómetro, estetoscopio, termómetro, oxímetro de pulso"
# nombre, especialidad, capacidad, equipamiento adicional
CONSULTORIOS = [
    ("Consultorio 01 - Medicina Interna", "MEDICINA INTERNA", 1, "negatoscopio"),
    ("Consultorio 02 - Medicina Interna", "MEDICINA INTERNA", 1, "negatoscopio"),
    ("Consultorio 03 - Cardiología", "CARDIOLOGÍA", 1, "electrocardiógrafo de 12 derivaciones"),
    ("Consultorio 04 - Neumología", "NEUMOLOGÍA", 1, "espirómetro, flujómetro"),
    ("Consultorio 05 - Gastroenterología", "GASTROENTEROLOGÍA", 1, "balanza con tallímetro"),
    ("Consultorio 06 - Pediatría", "PEDIATRÍA", 1, "balanza pediátrica, infantómetro, tallímetro"),
    ("Consultorio 07 - Pediatría", "PEDIATRÍA", 1, "balanza pediátrica, infantómetro, tallímetro"),
    ("Consultorio 08 - Ginecología y Obstetricia", "GINECOLOGÍA Y OBSTETRICIA", 1, "camilla ginecológica, lámpara de cuello de ganso, detector de latidos fetales"),
    ("Consultorio 09 - Ginecología y Obstetricia", "GINECOLOGÍA Y OBSTETRICIA", 1, "camilla ginecológica, lámpara de cuello de ganso, detector de latidos fetales"),
    ("Consultorio 10 - Cirugía General", "CIRUGÍA GENERAL", 1, "mesa de curaciones, lámpara de examen"),
    ("Consultorio 11 - Traumatología", "ORTOPEDIA Y TRAUMATOLOGÍA", 1, "negatoscopio, goniómetro"),
    ("Consultorio 12 - Urología", "UROLOGÍA", 1, "lámpara de examen"),
    ("Consultorio 13 - Otorrinolaringología", "OTORRINOLARINGOLOGÍA", 1, "otoscopio, rinoscopio, lámpara frontal"),
    ("Consultorio 14 - Medicina Física y Rehabilitación", "MEDICINA FÍSICA Y DE REHABILITACIÓN", 2, "goniómetro, martillo de reflejos, colchoneta"),
]


async def run():
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        nuevos_cat = 0
        ids = {}
        for categoria, valores in CATALOGO.items():
            for orden, (codigo, nombre) in enumerate(valores, 1):
                c = await db.scalar(select(Catalogo).where(Catalogo.tenant_id == TID, Catalogo.categoria == categoria, Catalogo.codigo == codigo))
                if not c:
                    c = Catalogo(tenant_id=TID, categoria=categoria, codigo=codigo, is_active=True)
                    db.add(c)
                    nuevos_cat += 1
                c.nombre, c.orden = nombre, orden
                await db.flush()
                ids[(categoria, codigo)] = c.id
        # Los grupos ocupacionales en uso están protegidos por la BD ("Catálogo utilizado; conserve el
        # registro y cree una nueva versión"): no se les reasigna tipo aquí; se hace desde Mantenimiento.

        piso = await db.scalar(select(Piso.id).where(Piso.tenant_id == TID).order_by(Piso.nombre).limit(1))
        esps = {e.nombre: e.id for e in (await db.scalars(select(Especialidad).where(Especialidad.tenant_id == TID))).all()}

        # El consultorio existente pasa a la nomenclatura institucional (conserva su id: lo usan agendas y citas).
        viejo = await db.scalar(select(Consultorio).where(Consultorio.tenant_id == TID, Consultorio.nombre.ilike("%prueba%")))
        if viejo and not await db.scalar(select(Consultorio.id).where(Consultorio.tenant_id == TID, Consultorio.nombre == CONSULTORIOS[0][0])):
            viejo.nombre = CONSULTORIOS[0][0]
        nuevos_cons = 0
        for nombre, esp, cap, extra in CONSULTORIOS:
            c = await db.scalar(select(Consultorio).where(Consultorio.tenant_id == TID, Consultorio.nombre == nombre))
            if not c:
                c = Consultorio(tenant_id=TID, nombre=nombre, is_active=True)
                db.add(c)
                nuevos_cons += 1
            c.especialidad_id, c.capacidad = esps[esp], cap
            c.piso_id = c.piso_id or piso
            c.equipamiento = f"{EQUIPO_BASE}, {extra}."
        await db.commit()
        total_cat = sum(len(v) for v in CATALOGO.values())
        print(f"Infraestructura (Reque): catálogo {total_cat} valores en {len(CATALOGO)} categorías ({nuevos_cat} nuevos); "
              f"{len(CONSULTORIOS)} consultorios ({nuevos_cons} nuevos, el existente renombrado).")


if __name__ == "__main__":
    asyncio.run(run())
