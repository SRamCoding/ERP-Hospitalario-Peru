"""Médicos de prueba por servicio para Creación de Roles del Hospital Reque (solo Reque).

Creación de Roles solo ofrece, para un rol médico, a los médicos del MISMO
servicio del rol; varios servicios no tenían ninguno. Este script agrega médicos
a cada servicio clínico con TODO lo que el rol exige para enviarse y aprobarse
(ver data/jornadas/README.md y creacion_roles/service.py::diagnosticar_rol):
profesión MED, tipo de trabajador, nivel remunerativo MED-*, grupo ocupacional,
servicio y departamento, fecha de ingreso, vínculo laboral del catálogo (D. Leg.
276 nombrado / D. Leg. 1057 CAS), jornada documentada de 150 h con sustento,
CMP habilitado y especialidad DEL SERVICIO validada con RNE.

Nombres ficticios. DNI 000098xx. CMP/RNE con el formato de prueba de Reque
("CMP-REQ-…"/"RNE-REQ-…"), que no coincide con números reales del Colegio
Médico. Idempotente por DNI.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_medicos_servicios_reque
"""
import asyncio
import random
from datetime import date

from sqlalchemy import select, func

import main  # noqa: F401
from app.core.tenant_db import get_tenant_sessionmaker
from app.sigarh.mantenimiento.models import GrupoOcupacional, NivelRemunerativo, Profesion, Servicio, TipoTrabajador
from app.sigarh.rrhh.models import Empleado, EmpleadoEspecialidad, Especialidad
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

# servicio -> [(especialidad, cantidad, cargo)]
PLAN = {
    "Medicina": [("MEDICINA INTERNA", 2, "Médico Internista"), ("CARDIOLOGÍA", 1, "Médico Cardiólogo"),
                 ("NEUMOLOGÍA", 1, "Médico Neumólogo"), ("GASTROENTEROLOGÍA", 1, "Médico Gastroenterólogo")],
    "Cirugía": [("CIRUGÍA GENERAL", 2, "Médico Cirujano General"), ("ORTOPEDIA Y TRAUMATOLOGÍA", 1, "Médico Traumatólogo"),
                ("UROLOGÍA", 1, "Médico Urólogo"), ("OTORRINOLARINGOLOGÍA", 1, "Médico Otorrinolaringólogo")],
    "Ginecología y Obstetricia": [("GINECOLOGÍA Y OBSTETRICIA", 6, "Médico Gineco-Obstetra")],
    "Anestesiología": [("ANESTESIOLOGÍA", 6, "Médico Anestesiólogo")],
    "Cuidados Intensivos": [("MEDICINA INTENSIVA", 6, "Médico Intensivista")],
    "Medicina de Emergencias": [("MEDICINA DE EMERGENCIAS Y DESASTRES", 6, "Médico Emergenciólogo")],
    "Apoyo Diagnóstico": [("RADIOLOGÍA", 3, "Médico Radiólogo"), ("PATOLOGÍA CLÍNICA", 2, "Médico Patólogo Clínico"),
                          ("ANATOMÍA PATOLÓGICA", 1, "Médico Anatomopatólogo")],
    "Rehabilitación": [("MEDICINA FÍSICA Y DE REHABILITACIÓN", 4, "Médico Fisiatra")],
}
NOMBRES_M = ["LUIS ALBERTO", "JOSE MANUEL", "CESAR AUGUSTO", "VICTOR HUGO", "JUAN CARLOS", "MIGUEL ANGEL", "ROBERTO CARLOS",
             "EDWIN JAVIER", "HECTOR RAUL", "FRANCISCO JAVIER", "OSCAR DANIEL", "RAUL ERNESTO", "ANDRES FELIPE", "WILMER ANTONIO",
             "JULIO CESAR", "PERCY ALFREDO", "DANIEL EDUARDO", "GUSTAVO ADOLFO", "NESTOR IVAN", "SERGIO ALONSO", "IVAN RODRIGO"]
NOMBRES_F = ["ROSA MARIA", "CLAUDIA PATRICIA", "MONICA ELENA", "KATHERINE PAOLA", "SANDRA LILIANA", "VANESSA MILAGROS",
             "JESSICA ROXANA", "ELIZABETH CAROLINA", "NATALY ALEJANDRA", "YESENIA DEL PILAR", "LILIANA ESTHER", "GIOVANNA IRIS",
             "FIORELLA ANDREA", "ROXANA BEATRIZ", "MARILYN SOFIA", "CECILIA TERESA", "KARLA VANESSA", "PATRICIA ROCIO",
             "SILVIA JANET", "ERIKA LORENA", "MILAGROS DEL CARMEN"]
APELLIDOS = ["SANTAMARIA", "CUSTODIO", "VALDERA", "INOÑAN", "TELLO", "MUNDACA", "SAAVEDRA", "BECERRA", "CARRASCO", "VASQUEZ",
             "CORONADO", "FERNANDEZ", "LEYVA", "SIRLOPU", "CAJUSOL", "PUICAN", "NIQUEN", "EFFIO", "BRAVO", "ZEÑA", "SOSA",
             "YOVERA", "LLONTOP", "CHAPOÑAN", "ROMERO", "DIAZ", "RIVAS", "OLIVOS", "GONZALES", "TORRES", "QUESQUEN", "CARLOS",
             "SEMINARIO", "PISFIL", "ANGELES", "HUAMAN", "MIO", "CALDERON", "UCHOFEN", "ARRASCUE"]


async def run():
    rnd = random.Random(20260925)
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        med = await db.scalar(select(Profesion).where(Profesion.tenant_id == TID, Profesion.codigo == "MED"))
        grupo = await db.scalar(select(GrupoOcupacional).where(GrupoOcupacional.id == med.grupo_ocupacional_id))
        tipos = {t.nombre: t for t in (await db.scalars(select(TipoTrabajador).where(TipoTrabajador.tenant_id == TID))).all()}
        niveles = (await db.scalars(select(NivelRemunerativo).where(NivelRemunerativo.tenant_id == TID,
                                                                    NivelRemunerativo.codigo.like("MED-%")).order_by(NivelRemunerativo.codigo))).all()
        servicios = {s.nombre: s for s in (await db.scalars(select(Servicio).where(Servicio.tenant_id == TID))).all()}
        esps = {e.nombre: e for e in (await db.scalars(select(Especialidad).where(Especialidad.tenant_id == TID))).all()}
        usados = {(e.nombres, e.apellido_paterno, e.apellido_materno) for e in (await db.scalars(select(Empleado).where(Empleado.tenant_id == TID))).all()}

        n, resumen = 0, {}
        for serv_nombre, plan in PLAN.items():
            serv = servicios[serv_nombre]
            for esp_nombre, cantidad, cargo in plan:
                esp = esps[esp_nombre]
                for _ in range(cantidad):
                    n += 1
                    dni = f"000098{n:02d}"
                    e = await db.scalar(select(Empleado).where(Empleado.tenant_id == TID, Empleado.dni == dni))
                    sexo = "F" if n % 2 else "M"
                    while True:
                        nombre = (rnd.choice(NOMBRES_F if sexo == "F" else NOMBRES_M), rnd.choice(APELLIDOS), rnd.choice(APELLIDOS))
                        if nombre[1] != nombre[2] and nombre not in usados:
                            usados.add(nombre)
                            break
                    if not e:
                        e = Empleado(tenant_id=TID, dni=dni, is_active=True)
                        db.add(e)
                        e.nombres, e.apellido_paterno, e.apellido_materno, e.sexo = nombre[0], nombre[1], nombre[2], sexo
                    nombrado = n % 3 != 0
                    e.tipo_trabajador_id = tipos["Nombrado" if nombrado else "Contratado CAS"].id
                    e.vinculo_laboral_codigo = "276_NOMBRADO" if nombrado else "1057_CONTRATADO"
                    e.modalidad = "Nombrado" if nombrado else "CAS"
                    e.nivel_remunerativo_id = rnd.choice(niveles).id
                    e.profesion_id, e.grupo_ocupacional_id = med.id, grupo.id
                    e.servicio_id, e.departamento_id = serv.id, serv.departamento_id
                    e.cargo_laboral, e.titulo_profesional = cargo, "Médico Cirujano"
                    e.fecha_nacimiento = date(rnd.randint(1972, 1991), rnd.randint(1, 12), rnd.randint(1, 28))
                    e.fecha_ingreso = date(rnd.randint(2010, 2024), rnd.randint(1, 12), 1)
                    e.jornada_mensual_horas = 150
                    e.jornada_sustento = (("Resolución de nombramiento" if nombrado else "Contrato administrativo de servicios")
                                          + "; jornada asistencial ordinaria de 150 horas mensuales (verificar documento físico).")
                    e.numero_cmp = e.numero_colegiatura = f"CMP-REQ-8{n:03d}"
                    e.numero_legajo = f"RQ-MED-8{n:03d}"
                    e.habilitado_colegio = True
                    e.correo = f"{e.nombres.split()[0].lower()}.{e.apellido_paterno.lower()}{n}@hospitalreque.gob.pe".replace("ñ", "n")
                    await db.flush()
                    if not await db.scalar(select(EmpleadoEspecialidad.id).where(EmpleadoEspecialidad.empleado_id == e.id,
                                                                                EmpleadoEspecialidad.especialidad_id == esp.id)):
                        db.add(EmpleadoEspecialidad(empleado_id=e.id, especialidad_id=esp.id, numero_rne=f"RNE-REQ-8{n:03d}", validado=True))
                    resumen[serv_nombre] = resumen.get(serv_nombre, 0) + 1
        await db.commit()

        print("Médicos agregados por servicio (Reque):")
        for serv_nombre in PLAN:
            total = await db.scalar(select(func.count()).select_from(Empleado).where(
                Empleado.tenant_id == TID, Empleado.servicio_id == servicios[serv_nombre].id,
                Empleado.profesion_id == med.id, Empleado.is_active.is_(True)))
            print(f"  {serv_nombre:28} +{resumen[serv_nombre]}  (total médicos en el servicio: {total})")


if __name__ == "__main__":
    asyncio.run(run())
