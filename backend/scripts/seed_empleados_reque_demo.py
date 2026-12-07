"""Inserta empleados reales (via servicio ORM real, no SQL crudo) en Hospital
Reque, cubriendo los grupos ocupacionales ya seeded (Profesional de la Salud
/ Tecnico Asistencial / Auxiliar Asistencial / Personal Administrativo), para
tener personal real con el que armar Roles de Turno en SIGARH de cara a una
presentacion.

Un solo uso: no es un fixture de test, los registros quedan en produccion.
No toca los 2 empleados ya existentes (GIRON VILLEGAS y REQUE SIMULADO) —
se salta cualquier DNI que ya exista.
"""
import asyncio
import uuid
from datetime import date

import main  # noqa: F401 - registra todo el metadata SQLAlchemy
from sqlalchemy import select

from app.core.tenant_db import get_tenant_sessionmaker, _tenant_engines
from app.sigarh.mantenimiento.models import GrupoOcupacional, Profesion, TipoTrabajador, NivelRemunerativo, Servicio, Departamento
from app.sigarh.rrhh.models import Empleado, Especialidad
from app.sigarh.rrhh.schemas import EmpleadoCreate, EmpleadoEspecialidadCreate
from app.sigarh.rrhh.service import crear_empleado

TENANT_ID = uuid.UUID("55540838-24a6-4e78-843b-f9b93e57733a")
DB_NAME = "his_hospital_reque"


async def _prof(db, codigo):
    return await db.scalar(select(Profesion).where(Profesion.tenant_id == TENANT_ID, Profesion.codigo == codigo))


async def _tt(db, codigo):
    return await db.scalar(select(TipoTrabajador).where(TipoTrabajador.tenant_id == TENANT_ID, TipoTrabajador.codigo == codigo))


async def _nivel(db, codigo):
    return await db.scalar(select(NivelRemunerativo).where(NivelRemunerativo.tenant_id == TENANT_ID, NivelRemunerativo.codigo == codigo))


async def _servicio(db, nombre):
    return await db.scalar(select(Servicio).where(Servicio.tenant_id == TENANT_ID, Servicio.nombre == nombre))


async def _departamento(db, nombre):
    return await db.scalar(select(Departamento).where(Departamento.tenant_id == TENANT_ID, Departamento.nombre == nombre))


async def _especialidad(db, nombre):
    return await db.scalar(select(Especialidad).where(Especialidad.tenant_id == TENANT_ID, Especialidad.nombre == nombre))


async def main_():
    Session = get_tenant_sessionmaker(DB_NAME)
    async with Session() as db:
        existentes = set((await db.execute(select(Empleado.dni).where(Empleado.tenant_id == TENANT_ID))).scalars().all())
        print("DNIs ya existentes en Reque:", sorted(existentes))

        prof_med = await _prof(db, "MED")
        prof_obs = await _prof(db, "OBS")
        prof_qfa = await _prof(db, "QFA")
        prof_tso = await _prof(db, "TSO")
        prof_psi = await _prof(db, "PSI")
        prof_tes = await _prof(db, "TES")
        prof_tas = await _prof(db, "TAS")
        prof_aas = await _prof(db, "AAS")
        prof_adm = await _prof(db, "ADM")

        tt_nombrado = await _tt(db, "TT-NOMBRADO")
        tt_contratado = await _tt(db, "TT-CONTRATADO")
        tt_cas = await _tt(db, "TT-CAS")

        serv_pediatria = await _servicio(db, "Pediatría")
        serv_cirugia = await _servicio(db, "Cirugía")
        serv_ginobst = await _servicio(db, "Ginecología y Obstetricia")
        serv_apoyodx = await _servicio(db, "Apoyo Diagnóstico")

        dep_farmacia = await _departamento(db, "Departamento de Farmacia")
        dep_enfermeria = await _departamento(db, "Departamento de Enfermería")

        esp_pediatria = await _especialidad(db, "PEDIATRÍA")
        esp_cirugia_gral = await _especialidad(db, "CIRUGÍA GENERAL")

        assert prof_med and prof_obs and prof_qfa and prof_tso and prof_psi and prof_tes and prof_tas and prof_aas and prof_adm, "falta alguna profesion base"
        assert serv_pediatria and serv_cirugia and serv_ginobst and serv_apoyodx, "falta algun servicio base"
        assert esp_pediatria and esp_cirugia_gral, "falta alguna especialidad base"

        nuevos = [
            # ── Médicos (categoria_personal: medicos) ─────────────────────
            dict(
                dni="00009992", nombres="CARLOS ALBERTO", apellido_paterno="QUISPE", apellido_materno="MAMANI",
                sexo="M", estado_civil="casado", fecha_nacimiento=date(1985, 4, 12),
                celular="987654321", correo="carlos.quispe@hospitalreque.gob.pe",
                profesion=prof_med, tipo_trabajador=tt_nombrado, vinculo_laboral_codigo="276_NOMBRADO",
                nivel_codigo="MED-3", servicio=serv_pediatria, departamento_id=serv_pediatria.departamento_id,
                cargo_laboral="Médico Pediatra", titulo_profesional="Médico Cirujano",
                institucion_formacion="Universidad Nacional Pedro Ruiz Gallo",
                fecha_ingreso=date(2021, 3, 1), numero_legajo="RQ-MED-0002",
                numero_cmp="CMP-REQ-0002", numero_colegiatura="CMP-REQ-0002", habilitado_colegio=True,
                jornada_mensual_horas=150, jornada_sustento="Resolución de nombramiento; jornada asistencial ordinaria de 150 horas mensuales (verificar resolución física).",
                especialidad=esp_pediatria,
            ),
            dict(
                dni="00009993", nombres="MARIA FERNANDA", apellido_paterno="FLORES", apellido_materno="CASTILLO",
                sexo="F", estado_civil="soltero", fecha_nacimiento=date(1988, 9, 23),
                celular="987654322", correo="maria.flores@hospitalreque.gob.pe",
                profesion=prof_med, tipo_trabajador=tt_contratado, vinculo_laboral_codigo="728_CONTRATADO",
                nivel_codigo="MED-2", servicio=serv_cirugia, departamento_id=serv_cirugia.departamento_id,
                cargo_laboral="Médico Cirujano General", titulo_profesional="Médico Cirujano",
                institucion_formacion="Universidad Nacional de Trujillo",
                fecha_ingreso=date(2022, 6, 15), numero_legajo="RQ-MED-0003",
                numero_cmp="CMP-REQ-0003", numero_colegiatura="CMP-REQ-0003", habilitado_colegio=True,
                jornada_mensual_horas=150, jornada_sustento="Contrato 728 vigente; jornada asistencial ordinaria de 150 horas mensuales (verificar contrato físico).",
                especialidad=esp_cirugia_gral,
            ),
            # ── Otros profesionales (categoria_personal: otros_profesionales) ──
            dict(
                dni="00009994", nombres="LUCIA ISABEL", apellido_paterno="RAMOS", apellido_materno="HUAMAN",
                sexo="F", estado_civil="conviviente", fecha_nacimiento=date(1990, 1, 5),
                celular="987654323", correo="lucia.ramos@hospitalreque.gob.pe",
                profesion=prof_obs, tipo_trabajador=tt_contratado, vinculo_laboral_codigo="728_CONTRATADO",
                nivel_codigo="OBS-II", servicio=serv_ginobst, departamento_id=serv_ginobst.departamento_id,
                cargo_laboral="Obstetra Asistencial", titulo_profesional="Obstetra",
                institucion_formacion="Universidad Nacional Pedro Ruiz Gallo",
                fecha_ingreso=date(2023, 2, 1), numero_legajo="RQ-OBS-0004",
                numero_colegiatura="COL-REQ-0004", habilitado_colegio=True,
            ),
            dict(
                dni="00009995", nombres="JOSE LUIS", apellido_paterno="TORRES", apellido_materno="VASQUEZ",
                sexo="M", estado_civil="casado", fecha_nacimiento=date(1983, 11, 30),
                celular="987654324", correo="jose.torres@hospitalreque.gob.pe",
                profesion=prof_qfa, tipo_trabajador=tt_cas, vinculo_laboral_codigo="1057_CONTRATADO",
                nivel_codigo="QFA-V", servicio=None, departamento_id=dep_farmacia.id if dep_farmacia else None,
                cargo_laboral="Químico Farmacéutico", titulo_profesional="Químico Farmacéutico",
                institucion_formacion="Universidad Nacional de Trujillo",
                fecha_ingreso=date(2024, 1, 15), numero_legajo="RQ-QFA-0005",
                numero_colegiatura="COL-REQ-0005", habilitado_colegio=True,
            ),
            dict(
                dni="00009996", nombres="ANA PATRICIA", apellido_paterno="MENDOZA", apellido_materno="ROJAS",
                sexo="F", estado_civil="soltero", fecha_nacimiento=date(1992, 7, 18),
                celular="987654325", correo="ana.mendoza@hospitalreque.gob.pe",
                profesion=prof_tso, tipo_trabajador=tt_contratado, vinculo_laboral_codigo="276_CONTRATADO",
                nivel_codigo="TSO-IV", servicio=None, departamento_id=None,
                cargo_laboral="Trabajadora Social", titulo_profesional="Trabajadora Social",
                institucion_formacion="Universidad Señor de Sipán",
                fecha_ingreso=date(2023, 8, 1), numero_legajo="RQ-TSO-0006",
                numero_colegiatura="COL-REQ-0006", habilitado_colegio=True,
            ),
            dict(
                dni="00009997", nombres="DIEGO ALONSO", apellido_paterno="CASTRO", apellido_materno="PAREDES",
                sexo="M", estado_civil="soltero", fecha_nacimiento=date(1991, 3, 27),
                celular="987654326", correo="diego.castro@hospitalreque.gob.pe",
                profesion=prof_psi, tipo_trabajador=tt_cas, vinculo_laboral_codigo="1057_CONTRATADO",
                nivel_codigo="PSI-V", servicio=None, departamento_id=None,
                cargo_laboral="Psicólogo Asistencial", titulo_profesional="Psicólogo",
                institucion_formacion="Universidad Nacional Pedro Ruiz Gallo",
                fecha_ingreso=date(2024, 4, 1), numero_legajo="RQ-PSI-0007",
                numero_colegiatura="COL-REQ-0007", habilitado_colegio=True,
            ),
            # ── Técnicos (categoria_personal: tecnicos) ────────────────────
            dict(
                dni="00009998", nombres="ROSA ELENA", apellido_paterno="VARGAS", apellido_materno="SALAZAR",
                sexo="F", estado_civil="casado", fecha_nacimiento=date(1989, 5, 9),
                celular="987654327", correo="rosa.vargas@hospitalreque.gob.pe",
                profesion=prof_tes, tipo_trabajador=tt_contratado, vinculo_laboral_codigo="276_CONTRATADO",
                nivel_codigo="TES-II", servicio=serv_apoyodx, departamento_id=serv_apoyodx.departamento_id,
                cargo_laboral="Técnico en Laboratorio y Rayos X", titulo_profesional="Técnico en Laboratorio Clínico",
                institucion_formacion="Instituto Superior Tecnológico Público Chiclayo",
                fecha_ingreso=date(2022, 10, 1), numero_legajo="RQ-TES-0008",
            ),
            dict(
                dni="00009999", nombres="MIGUEL ANGEL", apellido_paterno="CHAVEZ", apellido_materno="ORTIZ",
                sexo="M", estado_civil="soltero", fecha_nacimiento=date(1994, 12, 2),
                celular="987654328", correo="miguel.chavez@hospitalreque.gob.pe",
                profesion=prof_tas, tipo_trabajador=tt_cas, vinculo_laboral_codigo="1057_CONTRATADO",
                nivel_codigo="TAS-SPA", servicio=None, departamento_id=dep_enfermeria.id if dep_enfermeria else None,
                cargo_laboral="Técnico Asistencial de Enfermería", titulo_profesional="Técnico en Enfermería",
                institucion_formacion="Instituto Superior Tecnológico Público Chiclayo",
                fecha_ingreso=date(2023, 5, 1), numero_legajo="RQ-TAS-0009",
            ),
            dict(
                dni="00010000", nombres="KAREN SOFIA", apellido_paterno="PAREDES", apellido_materno="LUNA",
                sexo="F", estado_civil="soltero", fecha_nacimiento=date(1996, 8, 14),
                celular="987654329", correo="karen.paredes@hospitalreque.gob.pe",
                profesion=prof_aas, tipo_trabajador=tt_nombrado, vinculo_laboral_codigo="276_NOMBRADO",
                nivel_codigo="AAS-SPA", servicio=None, departamento_id=dep_enfermeria.id if dep_enfermeria else None,
                cargo_laboral="Auxiliar Asistencial de Enfermería", titulo_profesional=None,
                institucion_formacion=None,
                fecha_ingreso=date(2020, 1, 15), numero_legajo="RQ-AAS-0010",
            ),
            # ── Personal administrativo (sin categoria_personal: no asignable a Roles de Turno) ──
            dict(
                dni="00010001", nombres="JORGE ANTONIO", apellido_paterno="SILVA", apellido_materno="GUTIERREZ",
                sexo="M", estado_civil="casado", fecha_nacimiento=date(1980, 2, 20),
                celular="987654330", correo="jorge.silva@hospitalreque.gob.pe",
                profesion=prof_adm, tipo_trabajador=tt_cas, vinculo_laboral_codigo="1057_CONTRATADO",
                nivel_codigo=None, servicio=None, departamento_id=None,
                cargo_laboral="Especialista en Recursos Humanos", titulo_profesional="Administrador",
                institucion_formacion="Universidad Señor de Sipán",
                fecha_ingreso=date(2019, 6, 1), numero_legajo="RQ-ADM-0011",
            ),
            dict(
                dni="00010002", nombres="PATRICIA ALEJANDRA", apellido_paterno="NUNEZ", apellido_materno="RAMIREZ",
                sexo="F", estado_civil="soltero", fecha_nacimiento=date(1993, 10, 11),
                celular="987654331", correo="patricia.nunez@hospitalreque.gob.pe",
                profesion=prof_adm, tipo_trabajador=tt_cas, vinculo_laboral_codigo="1057_CONTRATADO",
                nivel_codigo=None, servicio=None, departamento_id=None,
                cargo_laboral="Asistente de Logística", titulo_profesional=None,
                institucion_formacion=None,
                fecha_ingreso=date(2023, 11, 1), numero_legajo="RQ-ADM-0012",
            ),
        ]

        creados = []
        for spec in nuevos:
            if spec["dni"] in existentes:
                print(f"SKIP (ya existe) dni={spec['dni']}")
                continue
            nivel = await _nivel(db, spec["nivel_codigo"]) if spec.get("nivel_codigo") else None
            servicio_obj = spec.get("servicio")
            especialidades = []
            if spec.get("especialidad"):
                especialidades.append(EmpleadoEspecialidadCreate(
                    especialidad_id=spec["especialidad"].id,
                    numero_rne=f"RNE-REQ-{spec['dni'][-4:]}", validado=True,
                ))
            payload = EmpleadoCreate(
                dni=spec["dni"], nombres=spec["nombres"],
                apellido_paterno=spec["apellido_paterno"], apellido_materno=spec["apellido_materno"],
                sexo=spec["sexo"], estado_civil=spec["estado_civil"], fecha_nacimiento=spec["fecha_nacimiento"],
                celular=spec["celular"], correo=spec["correo"],
                profesion_id=spec["profesion"].id, grupo_ocupacional_id=spec["profesion"].grupo_ocupacional_id,
                tipo_trabajador_id=spec["tipo_trabajador"].id, vinculo_laboral_codigo=spec["vinculo_laboral_codigo"],
                nivel_remunerativo_id=nivel.id if nivel else None,
                servicio_id=servicio_obj.id if servicio_obj else None,
                departamento_id=spec.get("departamento_id"),
                cargo_laboral=spec["cargo_laboral"], titulo_profesional=spec.get("titulo_profesional"),
                institucion_formacion=spec.get("institucion_formacion"),
                fecha_ingreso=spec["fecha_ingreso"], numero_legajo=spec.get("numero_legajo"),
                numero_cmp=spec.get("numero_cmp"), numero_colegiatura=spec.get("numero_colegiatura"),
                habilitado_colegio=bool(spec.get("habilitado_colegio", False)),
                jornada_mensual_horas=spec.get("jornada_mensual_horas"),
                jornada_sustento=spec.get("jornada_sustento"),
                especialidades=especialidades,
            )
            empleado = await crear_empleado(db, TENANT_ID, payload)
            creados.append((spec["dni"], empleado.nombre_completo))

        print(f"\nCreados {len(creados)} empleados nuevos en Hospital Reque:")
        for dni, nombre in creados:
            print(" -", dni, nombre)

    for motor in _tenant_engines.values():
        await motor.dispose()


asyncio.run(main_())
