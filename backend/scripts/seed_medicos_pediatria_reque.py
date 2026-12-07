"""Médicos de prueba para Pediatría del Hospital Reque (solo Reque).

Creación de Roles lista, para un rol médico, solo a los médicos del MISMO
servicio del rol. Pediatría tenía uno solo (QUISPE MAMANI, CARLOS ALBERTO). Este
script agrega 9 pediatras más con el mismo perfil laboral que él (tipo de
trabajador, vínculo, nivel, grupo ocupacional, departamento, jornada de 150 h
con sustento, CMP habilitado y especialidad Pediatría validada con RNE), para
que puedan programarse y el rol pase sus validaciones.

Nombres ficticios; DNI 00009970..00009978; CMP/RNE con el formato de prueba
"CMP-REQ-…"/"RNE-REQ-…" que ya usan los demás empleados de Reque (no son números
reales del Colegio Médico). Idempotente por DNI.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_medicos_pediatria_reque
"""
import asyncio

from sqlalchemy import select

import main  # noqa: F401
from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.rrhh.models import Empleado, EmpleadoEspecialidad
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

PLANTILLA_DNI = "00009992"  # QUISPE MAMANI, CARLOS ALBERTO (Médico Pediatra)
MEDICOS = [
    # dni, nombres, paterno, materno, sexo, nacimiento, ingreso
    ("00009970", "LUCIA FERNANDA", "SALAZAR", "PINTO", "F", (1986, 2, 17), (2019, 6, 1)),
    ("00009971", "JORGE LUIS", "CHAVEZ", "RAMIREZ", "M", (1982, 11, 3), (2016, 3, 1)),
    ("00009972", "PAOLA ANDREA", "VILLANUEVA", "ROJAS", "F", (1989, 7, 25), (2021, 8, 1)),
    ("00009973", "MARTIN ALONSO", "GUEVARA", "SIALER", "M", (1979, 4, 9), (2012, 1, 2)),
    ("00009974", "CAROLINA ISABEL", "DELGADO", "FARFAN", "F", (1987, 9, 14), (2020, 2, 1)),
    ("00009975", "RENATO JAVIER", "SANTISTEBAN", "LLONTOP", "M", (1984, 1, 30), (2017, 10, 2)),
    ("00009976", "GABRIELA SOFIA", "MONTENEGRO", "CABREJOS", "F", (1990, 5, 6), (2022, 4, 1)),
    ("00009977", "ALBERTO ENRIQUE", "PISFIL", "CHAPOÑAN", "M", (1981, 8, 21), (2014, 7, 1)),
    ("00009978", "DIANA MILAGROS", "ACOSTA", "BANCES", "F", (1988, 12, 11), (2019, 11, 4)),
]
COPIAR = ("vinculo_laboral_codigo", "jornada_mensual_horas", "jornada_sustento", "tipo_trabajador_id", "nivel_remunerativo_id",
          "grupo_ocupacional_id", "profesion_id", "departamento_id", "servicio_id", "modalidad", "habilitado_colegio")


async def run():
    from datetime import date
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        base = await db.scalar(select(Empleado).where(Empleado.tenant_id == TID, Empleado.dni == PLANTILLA_DNI))
        esp = await db.scalar(select(EmpleadoEspecialidad).where(EmpleadoEspecialidad.empleado_id == base.id))
        creados = 0
        for i, (dni, nombres, pat, mat, sexo, nac, ing) in enumerate(MEDICOS, start=20):
            e = await db.scalar(select(Empleado).where(Empleado.tenant_id == TID, Empleado.dni == dni))
            if not e:
                e = Empleado(tenant_id=TID, dni=dni, is_active=True)
                db.add(e)
                creados += 1
            e.nombres, e.apellido_paterno, e.apellido_materno, e.sexo = nombres, pat, mat, sexo
            e.fecha_nacimiento, e.fecha_ingreso = date(*nac), date(*ing)
            for campo in COPIAR:
                setattr(e, campo, getattr(base, campo))
            e.cargo_laboral, e.titulo_profesional = "Médico Pediatra", "Médico Cirujano"
            e.numero_cmp = e.numero_colegiatura = f"CMP-REQ-00{i}"
            e.numero_legajo = f"RQ-MED-00{i}"
            e.correo = f"{nombres.split()[0].lower()}.{pat.lower()}@hospitalreque.gob.pe".replace("ñ", "n")
            await db.flush()
            if not await db.scalar(select(EmpleadoEspecialidad.id).where(EmpleadoEspecialidad.empleado_id == e.id,
                                                                        EmpleadoEspecialidad.especialidad_id == esp.especialidad_id)):
                db.add(EmpleadoEspecialidad(empleado_id=e.id, especialidad_id=esp.especialidad_id,
                                            numero_rne=f"RNE-REQ-99{i}", validado=True))
        await db.commit()
        total = await db.scalar(select(__import__("sqlalchemy").func.count()).select_from(Empleado).where(
            Empleado.tenant_id == TID, Empleado.servicio_id == base.servicio_id, Empleado.profesion_id == base.profesion_id,
            Empleado.is_active.is_(True)))
        print(f"Pediatría (Reque): {creados} médicos nuevos; ahora hay {total} médicos en el servicio.")


if __name__ == "__main__":
    asyncio.run(run())
