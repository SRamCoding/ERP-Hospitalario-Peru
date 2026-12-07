"""Prepara un caso de demo listo para 'Atencion Medica' HOY en Hospital Reque:
paciente nuevo -> programacion medica de hoy -> cita -> cita confirmada ->
triaje registrado. Queda a un paso de abrir la Atencion Medica real desde el
panel (cuenta 'andersongv', medico REQUE SIMULADO ya colegiado y con
especialidad Medicina Interna validada).

Usa los servicios reales (create_patient/create_programacion/create_cita/
confirmar_cita/create_triaje), no SQL crudo. Un solo uso: si ya existe un
paciente con el mismo DNI, no se duplica.
"""
import asyncio
import uuid
from datetime import date

import main  # noqa: F401
from sqlalchemy import select

from app.core.tenant_db import get_tenant_sessionmaker, _tenant_engines
from app.hospital.admision.models import Patient
from app.hospital.admision.schemas import PatientCreate
from app.hospital.admision.service import create_patient
from app.hospital.consulta_externa.schemas import ProgramacionMedicaCreate, CitaCreate, TriajeCreate
from app.hospital.consulta_externa.service import create_programacion, create_cita, confirmar_cita, create_triaje

TENANT_ID = uuid.UUID("55540838-24a6-4e78-843b-f9b93e57733a")
DB_NAME = "his_hospital_reque"

MEDICO_ID = uuid.UUID("e240638f-995e-43bd-bf80-7bca417d8526")  # REQUE SIMULADO, MEDICO DE PRUEBA
SERVICIO_MEDICINA_ID = uuid.UUID("cc834e60-b15a-56cc-b0c4-64bd55b1e3b9")
ESPECIALIDAD_MED_INTERNA_ID = uuid.UUID("c6134622-1c37-5db6-871f-e9bbe009ab74")
CONSULTORIO_ID = uuid.UUID("3c28e5dd-9375-4972-9e6a-2c38bef8d1f4")

DNI_PACIENTE = "00010005"


async def main_():
    Session = get_tenant_sessionmaker(DB_NAME)
    async with Session() as db:
        existente = await db.scalar(select(Patient).where(Patient.tenant_id == TENANT_ID, Patient.dni == DNI_PACIENTE))
        if existente:
            print(f"El paciente {DNI_PACIENTE} ya existe (id={existente.id}); no se duplica. Corre el script de limpieza si quieres regenerar el caso.")
            return

        paciente = await create_patient(db, TENANT_ID, PatientCreate(
            document_type="DNI", dni=DNI_PACIENTE,
            first_name="PEDRO ANTONIO", last_name_paterno="VILCA", last_name_materno="SANTOS",
            birth_date=date(1975, 5, 14), gender="M",
            marital_status="casado", education_level="secundaria_completa", occupation="Agricultor",
            phone="987001122", phone_is_whatsapp=True,
            address="Calle Grau 245", department_id="14", province_id="1401", district_id="140113",
            populated_center="Reque", country="Peru",
            insurance_type="SIS", insurance_number="SIS-REQ-00010005",
        ))
        print("Paciente creado:", paciente.id, paciente.full_name)

        hoy = date.today()
        programacion = await create_programacion(db, TENANT_ID, ProgramacionMedicaCreate(
            medico_id=MEDICO_ID, servicio_id=SERVICIO_MEDICINA_ID, especialidad_id=ESPECIALIDAD_MED_INTERNA_ID,
            consultorio_id=CONSULTORIO_ID, fecha=hoy, turno="MAÑANA",
            hora_inicio="08:00", hora_fin="12:00", tiempo_promedio_atencion=15,
            tipo_servicio="CONSULTORIO_EXTERNO", modalidad="PRESENCIAL", mostrar_en_consultorio=True,
            descripcion="Demo: consulta externa Medicina Interna",
        ))
        print("Programacion creada:", programacion["id"], programacion["fecha"])

        cita = await create_cita(db, TENANT_ID, CitaCreate(
            programacion_medica_id=programacion["id"], patient_id=paciente.id,
            hora_inicio="08:00", hora_fin="08:15", tipo_consulta="Consulta externa - primera vez",
            observacion="Caso de demo preparado para presentacion.",
        ))
        print("Cita creada:", cita["id"], cita["estado"])

        cita = await confirmar_cita(db, TENANT_ID, cita["id"])
        print("Cita confirmada:", cita["estado"])

        triaje = await create_triaje(db, TENANT_ID, cita["id"], TriajeCreate(
            pulso=76, temperatura=36.7, presion_sistolica=118, presion_diastolica=76,
            frecuencia_cardiaca=76, frecuencia_respiratoria=18,
            peso=72.0, talla=168.0, saturacion_o2=97.0,
        ))
        print("Triaje registrado:", triaje.id)

        print("\nListo. Paciente:", paciente.full_name, f"(DNI {DNI_PACIENTE})")
        print("Cita id:", cita["id"], "| hora 08:00-08:15 |", hoy)
        print("Entrar como 'andersongv' (medico) y abrir Atencion Medica de esta cita.")

    for motor in _tenant_engines.values():
        await motor.dispose()


asyncio.run(main_())
