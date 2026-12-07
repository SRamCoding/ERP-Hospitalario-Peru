"""Datos para los submódulos de Admisión del panel hospitalario (solo Reque).

Todo pasa por las funciones reales de los servicios (mismas validaciones que la UI):
- Anuncios: create_anuncio, publicados por la cuenta de Archivo/Admisión.
- Lista de espera: create_lista_espera sobre pacientes reales, en servicios y
  especialidades que tienen médicos asignados.
- Mensajito: enviar_mensaje entre cuentas reales del panel hospitalario. Solo el
  perfil administrador tiene el módulo Admisión, por eso la mayoría va a su rol.
- Altas: flujo completo de Emergencia (admisión -> triaje -> atención con destino
  ALTA -> firma con PIN del médico). Altas solo lista atenciones de Emergencia
  firmadas con destino "ALTA" y hospitalizaciones dadas de alta.

Repetible: omite lo que ya existe (por título, paciente+especialidad, contenido
o paciente con alta de Emergencia).

Uso (desde backend/):
  PIN_FIRMA=<pin del médico> venv/Scripts/python.exe -m scripts.seed_admision_reque
"""
import asyncio
import os

from sqlalchemy import select

import main  # noqa: F401
from app.auth.models import User
from app.core.security import verificar_pin
from app.core.tenant_db import get_tenant_sessionmaker
from app.hospital.admision import service as adm
from app.hospital.admision.models import Anuncio, ListaEspera, Mensaje, Patient
from app.hospital.admision.schemas import AnuncioCreate, ListaEsperaCreate, MensajeCreate
from app.hospital.emergencia import service as emg
from app.hospital.emergencia.models import AdmisionEmergencia, AtencionEmergencia
from app.hospital.emergencia.schemas import (AdmisionEmergenciaCreate, AtencionEmergenciaCreate,
                                             EmergenciaDiagnosticoCreate, TriajeEmergenciaCreate)
from app.sigarh.general.models import DiagnosticoCIE10
from scripts.seed_flujo_imagenes_reque import DB_REQUE, TID

# Servicio / especialidad con médicos asignados en Reque
MEDICINA = "cc834e60-b15a-56cc-b0c4-64bd55b1e3b9"
CIRUGIA = "9444ad65-b44c-5be1-ae87-76b986da9693"
PEDIATRIA = "8bc9662a-bdfd-5d9a-b0e6-0221d80a5e81"
GINECO = "846cc736-34ad-5e07-9ccf-af30ebee9a03"
REHAB = "a7c1f590-bef8-541f-959b-60f400293896"
ESP = {
    "cardiologia": "d7449984-8735-569a-8f65-51b3aef45a5a",
    "medicina_interna": "c6134622-1c37-5db6-871f-e9bbe009ab74",
    "gastroenterologia": "d51ebe14-46f7-54eb-b4da-33d9ab1f15ec",
    "pediatria": "874a552f-7920-5b2a-8468-59591ab4da3d",
    "gineco": "29f35370-472c-5cea-a7d2-126d10786b61",
    "cirugia_general": "1a98f014-4677-5d8b-81f5-bc4fea19ccd1",
    "traumatologia": "4588bb40-d804-5043-915b-e16f9974adba",
    "rehabilitacion": "f916f9c1-ac9c-557e-bcd1-179406afdf82",
}

ANUNCIOS = [
    ("Horario de atención de Admisión",
     "Admisión de Consulta Externa atiende de lunes a sábado de 7:00 a 13:00 horas. "
     "Admisión de Emergencia atiende las 24 horas, todos los días."),
    ("Pacientes SIS: documento para la cita",
     "Para otorgar la cita, el paciente debe presentar su DNI. La afiliación al SIS se verifica en línea "
     "al momento de registrar la cita."),
    ("Actualización de datos del paciente",
     "Al entregar una cita, confirme con el paciente su teléfono y dirección. Estos datos se usan para "
     "avisarle de reprogramaciones y cupos liberados."),
    ("Entrega de historias clínicas a consultorios",
     "Archivo Clínico entrega las historias clínicas físicas a los consultorios antes del inicio de cada "
     "turno. Al terminar el turno, devolverlas a Archivo."),
    ("Uso de la lista de espera",
     "Si no hay cupo en la programación, registre al paciente en Lista de Espera. Cuando se libere un cupo, "
     "se le llamará primero a los casos urgentes y luego por orden de registro."),
]

# (DNI, servicio, especialidad, motivo, prioridad)
LISTA_ESPERA = [
    ("16789234", MEDICINA, "cardiologia", "Cita de control solicitada; cupos de la semana agotados", "normal"),
    ("18234567", MEDICINA, "medicina_interna", "Paciente adulta mayor; se prioriza al liberarse un cupo", "urgente"),
    ("84567123", PEDIATRIA, "pediatria", "Sin cupo en el turno mañana; la madre solicita el primer cupo disponible", "normal"),
    ("46782315", GINECO, "gineco", "Sin cupo en la programación actual", "normal"),
    ("31567892", CIRUGIA, "cirugia_general", "Referido desde centro de salud para evaluación por la especialidad", "urgente"),
    ("47125836", CIRUGIA, "traumatologia", "Control indicado al alta de Emergencia", "normal"),
    ("29845671", MEDICINA, "gastroenterologia", "Control indicado al alta de Emergencia", "normal"),
    ("73456129", REHAB, "rehabilitacion", "Sin cupo disponible en la semana", "normal"),
]

# Altas de Emergencia: (DNI, fuente, acompañante, triaje, atención, CIE-10)
ALTAS_EMERGENCIA = [
    ("47125836", "SIS", None,
     dict(prioridad="III", pulso=82, temperatura=36.6, presion_sistolica=120, presion_diastolica=78,
          frecuencia_cardiaca=82, frecuencia_respiratoria=18, peso=76, talla=1.72, saturacion_o2=98),
     dict(motivo_consulta="Dolor e hinchazón en tobillo derecho tras torcedura jugando fútbol, 3 horas de evolución.",
          examen_clinico="Edema leve perimaleolar externo derecho, dolor a la palpación del ligamento peroneoastragalino "
                         "anterior. Sin deformidad. Pulsos distales presentes. Marcha claudicante.",
          plan_tratamiento="Reposo relativo, hielo local y elevación del miembro. Vendaje compresivo. "
                           "Paracetamol 500 mg VO cada 8 horas por 3 días. Control por Traumatología en 7 días."),
     "S934"),
    ("29845671", "SIS", None,
     dict(prioridad="III", pulso=88, temperatura=36.8, presion_sistolica=130, presion_diastolica=82,
          frecuencia_cardiaca=88, frecuencia_respiratoria=18, peso=64, talla=1.55, saturacion_o2=97),
     dict(motivo_consulta="Dolor en la boca del estómago tipo ardor, de 2 días, que aumenta después de las comidas.",
          examen_clinico="Abdomen blando, depresible, dolor leve a la palpación en epigastrio. "
                         "Sin signos de irritación peritoneal. Ruidos hidroaéreos presentes.",
          plan_tratamiento="Omeprazol 20 mg VO en ayunas por 14 días. Dieta blanda, evitar irritantes y AINE. "
                           "Control por Gastroenterología."),
     "K297"),
    ("81234567", "SIS", dict(acompanante_nombre="Vega Ramos, Teresa", acompanante_parentesco="Madre",
                             acompanante_telefono="979654321"),
     dict(prioridad="III", pulso=96, temperatura=38.4, presion_sistolica=110, presion_diastolica=70,
          frecuencia_cardiaca=96, frecuencia_respiratoria=20, peso=55, talla=1.65, saturacion_o2=98),
     dict(motivo_consulta="Dolor de garganta y fiebre de 1 día de evolución.",
          examen_clinico="Amígdalas hipertróficas y eritematosas, sin exudado. Adenopatía submaxilar dolorosa. "
                         "Pulmones con buen pasaje de aire.",
          plan_tratamiento="Paracetamol 500 mg VO cada 6 horas si hay fiebre. Abundantes líquidos. "
                           "Volver si hay dificultad para tragar o la fiebre persiste más de 48 horas."),
     "J039"),
    ("75123468", "Particular", None,
     dict(prioridad="III", pulso=78, temperatura=36.5, presion_sistolica=115, presion_diastolica=75,
          frecuencia_cardiaca=78, frecuencia_respiratoria=16, peso=58, talla=1.60, saturacion_o2=99),
     dict(motivo_consulta="Dolor de cabeza opresivo en ambos lados, de 6 horas, después de jornada laboral prolongada.",
          examen_clinico="Despierta, orientada. Sin rigidez de nuca. Examen neurológico sin déficit focal. "
                         "Contractura de músculos cervicales posteriores.",
          plan_tratamiento="Paracetamol 500 mg VO cada 8 horas por 2 días. Descanso e hidratación. "
                           "Volver si el dolor empeora o aparecen vómitos o alteraciones de la visión."),
     "G442"),
]

# (remitente, destinatario usuario | None, destinatario rol | None, DNI paciente | None, contenido)
MENSAJES = [
    ("archivo.qa", "medico.imagenes.qa", None, "22345678",
     "Dr. Montalvo, la historia clínica física de la paciente ya fue digitalizada y puede consultarla en el archivo electrónico."),
    ("imagenologo.qa", "medico.imagenes.qa", None, "42678913",
     "La tomografía de cráneo del paciente quedó agendada. Le aviso en cuanto el informe esté validado."),
    ("medico.imagenes.qa", None, "archivo", "47125836",
     "Solicito la historia clínica física del paciente para revisar sus antecedentes antes del control."),
    ("medico.imagenes.qa", None, "administrador", "29845671",
     "La paciente fue dada de alta de Emergencia. Por favor programarle un control en Gastroenterología."),
    ("archivo.qa", None, "administrador", "22345678",
     "La historia clínica de la paciente quedó digitalizada. La versión física se mantiene en Archivo."),
    ("imagenologo.qa", None, "administrador", "45781236",
     "La resonancia de cerebro de la paciente está agendada. Favor de confirmarle la fecha por teléfono."),
    ("farmaceutico.qa", None, "administrador", None,
     "¿Podrían confirmar el horario de atención de Farmacia para publicarlo en Anuncios?"),
    ("cajero.qa", None, "administrador", None,
     "Por favor, recordar a los pacientes particulares que pasen por Caja antes de su atención en consultorio."),
    ("farmaceutico.qa", None, "medico", None,
     "Para agilizar la dispensación, por favor consignen en la receta el nombre genérico (DCI), la concentración "
     "y la duración del tratamiento."),
]


def ctx(u: User) -> dict:
    return {"sub": str(u.id), "tenant_id": str(TID), "name": u.name, "role": u.role}


async def run():
    pin = os.environ.get("PIN_FIRMA")
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        usuarios = {u.username: u for u in (await db.scalars(select(User).where(User.username.in_(
            ["archivo.qa", "imagenologo.qa", "medico.imagenes.qa", "cajero.qa", "farmaceutico.qa"])))).all()}
        pacientes = {p.dni: p for p in (await db.scalars(select(Patient).where(Patient.tenant_id == TID))).all()}
        admision = ctx(usuarios["archivo.qa"])

        # Anuncios
        n = 0
        existentes = set((await db.scalars(select(Anuncio.titulo).where(Anuncio.tenant_id == TID))).all())
        for titulo, contenido in ANUNCIOS:
            if titulo not in existentes:
                await adm.create_anuncio(db, TID, AnuncioCreate(titulo=titulo, contenido=contenido), admision)
                n += 1
        print(f"Anuncios: {n} nuevos")

        # Lista de espera
        n = 0
        for dni, servicio, esp, motivo, prioridad in LISTA_ESPERA:
            p = pacientes[dni]
            ya = await db.scalar(select(ListaEspera.id).where(ListaEspera.tenant_id == TID, ListaEspera.patient_id == p.id,
                ListaEspera.especialidad_id == ESP[esp], ListaEspera.estado == "pendiente"))
            if not ya:
                await adm.create_lista_espera(db, TID, ListaEsperaCreate(patient_id=p.id, servicio_id=servicio,
                    especialidad_id=ESP[esp], motivo=motivo, prioridad=prioridad), admision)
                n += 1
        print(f"Lista de espera: {n} nuevos")

        # Altas de Emergencia
        medico = usuarios["medico.imagenes.qa"]
        if pin and not (medico.firma_pin_hash and verificar_pin(medico.firma_pin_hash, pin)):
            raise SystemExit("PIN_FIRMA no coincide con el PIN del médico; no se cargó ninguna alta.")
        cie = {c.codigo_cie10: c.id for c in (await db.scalars(select(DiagnosticoCIE10).where(
            DiagnosticoCIE10.tenant_id == TID, DiagnosticoCIE10.codigo_cie10.in_([a[5] for a in ALTAS_EMERGENCIA])))).all()}
        n = 0
        for dni, fuente, acomp, triaje, atencion, codigo in ALTAS_EMERGENCIA:
            p = pacientes[dni]
            ya = await db.scalar(select(AtencionEmergencia.id).join(AdmisionEmergencia,
                AdmisionEmergencia.id == AtencionEmergencia.admision_id).where(AdmisionEmergencia.tenant_id == TID,
                AdmisionEmergencia.patient_id == p.id, AtencionEmergencia.destino_atencion == "ALTA"))
            if ya:
                continue
            if not pin:
                print("  Falta PIN_FIRMA: no se cargan altas de Emergencia")
                break
            a = await emg.create_admision(db, TID, AdmisionEmergenciaCreate(patient_id=p.id, fuente_financiamiento=fuente,
                                                                          **(acomp or {})))
            await emg.create_triaje_emergencia(db, TID, a["id"], TriajeEmergenciaCreate(**triaje))
            await emg.create_atencion_emergencia(db, TID, a["id"], AtencionEmergenciaCreate(destino_atencion="ALTA",
                diagnosticos=[EmergenciaDiagnosticoCreate(diagnostico_cie10_id=cie[codigo])], **atencion))
            await emg.firmar_atencion_emergencia(db, TID, a["id"], ctx(medico), pin)
            print(f"  Alta {a['numero_cuenta']} - {p.full_name}")
            n += 1
        print(f"Altas de Emergencia: {n} nuevas")

        # Mensajito
        n = 0
        for remitente, dest_user, dest_rol, dni, contenido in MENSAJES:
            r = usuarios[remitente]
            ya = await db.scalar(select(Mensaje.id).where(Mensaje.tenant_id == TID, Mensaje.remitente_user_id == r.id,
                                                          Mensaje.contenido == contenido))
            if not ya:
                await adm.enviar_mensaje(db, TID, MensajeCreate(contenido=contenido,
                    destinatario_user_id=usuarios[dest_user].id if dest_user else None, destinatario_role=dest_rol,
                    patient_id=pacientes[dni].id if dni else None), ctx(r))
                n += 1
        print(f"Mensajes: {n} nuevos")


if __name__ == "__main__":
    asyncio.run(run())
