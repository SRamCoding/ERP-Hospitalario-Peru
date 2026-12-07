"""Cierra el hueco de personal para las categorias 'residentes' e 'internos'
de Creacion de Roles en Hospital Reque: crea un Medico Residente y un Interno
de Medicina reales, usando los TipoTrabajador TT-RESIDENTE/TT-INTERNO recien
agregados en escalas_catalogo.py (ver backfill_tipos_residente_interno.py).

Un solo uso; no es un fixture de test, los registros quedan.
"""
import asyncio
import uuid
from datetime import date

import main  # noqa: F401
from sqlalchemy import select

from app.core.tenant_db import get_tenant_sessionmaker, _tenant_engines
from app.sigarh.mantenimiento.models import Profesion, TipoTrabajador, Servicio
from app.sigarh.rrhh.models import Empleado
from app.sigarh.rrhh.schemas import EmpleadoCreate
from app.sigarh.rrhh.service import crear_empleado

TENANT_ID = uuid.UUID("55540838-24a6-4e78-843b-f9b93e57733a")
DB_NAME = "his_hospital_reque"


async def main_():
    Session = get_tenant_sessionmaker(DB_NAME)
    async with Session() as db:
        existentes = set((await db.execute(select(Empleado.dni).where(Empleado.tenant_id == TENANT_ID))).scalars().all())

        prof_med = await db.scalar(select(Profesion).where(Profesion.tenant_id == TENANT_ID, Profesion.codigo == "MED"))
        tt_residente = await db.scalar(select(TipoTrabajador).where(TipoTrabajador.tenant_id == TENANT_ID, TipoTrabajador.codigo == "TT-RESIDENTE"))
        tt_interno = await db.scalar(select(TipoTrabajador).where(TipoTrabajador.tenant_id == TENANT_ID, TipoTrabajador.codigo == "TT-INTERNO"))
        serv_medicina = await db.scalar(select(Servicio).where(Servicio.tenant_id == TENANT_ID, Servicio.nombre == "Medicina"))
        assert prof_med and tt_residente and tt_interno and serv_medicina, "faltan catalogos base (correr backfill_tipos_residente_interno.py primero)"

        creados = []

        if "00010003" not in existentes:
            residente = await crear_empleado(db, TENANT_ID, EmpleadoCreate(
                dni="00010003", nombres="FERNANDO JAVIER", apellido_paterno="RIOS", apellido_materno="DELGADO",
                sexo="M", estado_civil="soltero", fecha_nacimiento=date(1996, 6, 3),
                celular="987654332", correo="fernando.rios@hospitalreque.gob.pe",
                profesion_id=prof_med.id, grupo_ocupacional_id=prof_med.grupo_ocupacional_id,
                tipo_trabajador_id=tt_residente.id, vinculo_laboral_codigo=None,
                servicio_id=serv_medicina.id, departamento_id=serv_medicina.departamento_id,
                cargo_laboral="Médico Residente - Medicina Interna", titulo_profesional="Médico Cirujano",
                institucion_formacion="Universidad Nacional Pedro Ruiz Gallo",
                fecha_ingreso=date(2025, 3, 1), numero_legajo="RQ-RES-0013",
                numero_cmp="CMP-REQ-0013", numero_colegiatura="CMP-REQ-0013", habilitado_colegio=True,
            ))
            creados.append(("00010003", residente.nombre_completo))

        if "00010004" not in existentes:
            interno = await crear_empleado(db, TENANT_ID, EmpleadoCreate(
                dni="00010004", nombres="ANDREA NICOLE", apellido_paterno="MORALES", apellido_materno="VEGA",
                sexo="F", estado_civil="soltero", fecha_nacimiento=date(2000, 9, 21),
                celular="987654333", correo="andrea.morales@hospitalreque.gob.pe",
                tipo_trabajador_id=tt_interno.id, vinculo_laboral_codigo=None,
                servicio_id=serv_medicina.id, departamento_id=serv_medicina.departamento_id,
                cargo_laboral="Interno de Medicina", titulo_profesional=None,
                institucion_formacion="Universidad Nacional Pedro Ruiz Gallo",
                fecha_ingreso=date(2026, 1, 2), numero_legajo="RQ-INT-0014",
            ))
            creados.append(("00010004", interno.nombre_completo))

        print(f"Creados {len(creados)} empleados nuevos:")
        for dni, nombre in creados:
            print(" -", dni, nombre)

    for motor in _tenant_engines.values():
        await motor.dispose()


asyncio.run(main_())
