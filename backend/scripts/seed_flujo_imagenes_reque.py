"""Simulación del flujo Consulta Externa -> Imágenes en el Hospital Reque (pruebas).

Tres pacientes reales de Reque con cita el 25/09/2026 (06:00-09:00): cita,
triaje, atención médica firmada con la prestación IMAGEN y la orden de imagen
pendiente, lista para que el imagenólogo la procese (y, a futuro, para
enviarse a PaxeraHealth: la orden es el punto de integración).

Todo pasa por las funciones reales de servicio (mismas validaciones que la
UI). Crea además, si faltan: el SystemRole central 'imagenologo', el catálogo
de 3 estudios (sin código ni tarifa: se completan en SIGARH), un médico y un
tecnólogo médico de prueba, el rol/perfil SIGARH de Imagenología y las dos
cuentas del panel hospitalario. Las contraseñas y el PIN se imprimen una sola vez.

Uso (desde backend/):  venv/Scripts/python.exe -m scripts.seed_flujo_imagenes_reque
"""
import asyncio
import json
import secrets
import string
import uuid
from datetime import date, datetime, timedelta

import bcrypt
from sqlalchemy import select

import main  # noqa: F401  registra todo el metadata
from app.admin.roles.models import SystemRole
from app.auth.models import User
from app.core.database import AsyncSessionLocal
from app.core.tenant_db import get_tenant_sessionmaker
from app.hospital.admision.models import Patient
from app.hospital.consulta_externa import service as ce
from app.hospital.consulta_externa.models import AtencionMedica, Cita, OrdenImagen, ProgramacionMedica, Triaje
from app.hospital.consulta_externa.schemas import (
    AtencionMedicaCreate, CitaCreate, OrdenImagenCreate, ProgramacionMedicaCreate, TriajeCreate,
)
from app.sigarh.general.models import DiagnosticoCIE10
from app.sigarh.imagenologia.models import ExamenImagenologia
from app.sigarh.mantenimiento import hospital_users
from app.sigarh.mantenimiento.models import PerfilUsuario, Profesion, RolSistema
from app.sigarh.mantenimiento.schemas import UsuarioSigarhCreate
from app.sigarh.rrhh.models import Empleado

TID = uuid.UUID("55540838-24a6-4e78-843b-f9b93e57733a")  # Hospital Reque
DB_REQUE = "his_hospital_reque"
FECHA = date(2026, 9, 25)
SERVICIO_MEDICINA = uuid.UUID("cc834e60-b15a-56cc-b0c4-64bd55b1e3b9")
SERVICIO_APOYO_DX = uuid.UUID("bcca4912-cdb3-5830-8013-21533e010d01")
ESP_MEDICINA_INTERNA = uuid.UUID("c6134622-1c37-5db6-871f-e9bbe009ab74")
CONSULTORIO = uuid.UUID("3c28e5dd-9375-4972-9e6a-2c38bef8d1f4")
PERFIL_MEDICO_CE = uuid.UUID("51cc76ef-ed42-4ae9-ab1c-694772936a4a")  # "Médico de consulta externa"
EMPLEADO_PLANTILLA = uuid.UUID("e240638f-995e-43bd-bf80-7bca417d8526")  # médico de prueba existente
# Hora de Lima (UTC-5) -> la app guarda datetime.utcnow() naive.
UTC_OFFSET_H = 5

ESTUDIOS = {
    "RX_TORAX": dict(modalidad="RADIOGRAFÍA", nombre="RADIOGRAFÍA DE TÓRAX", parte_cuerpo="Tórax", duracion_min=15),
    "TC_CRANEO": dict(modalidad="TOMOGRAFÍA", nombre="TOMOGRAFÍA DE CRÁNEO", parte_cuerpo="Cráneo", duracion_min=30),
    "RM_CEREBRO": dict(modalidad="RESONANCIA MAGNÉTICA", nombre="RESONANCIA MAGNÉTICA DE CEREBRO", parte_cuerpo="Cerebro", duracion_min=45),
}

NO_REFIERE = "No refiere"
PACIENTES = [
    dict(dni="22345678", hora=("06:00", "06:20"), estudio="RX_TORAX", cie10="R05X",
         triaje=dict(pulso=84, temperatura=37.2, presion_sistolica=128, presion_diastolica=78, frecuencia_cardiaca=84,
                     frecuencia_respiratoria=20, peso=62.0, talla=156.0, saturacion_o2=95.0),
         motivo="Tos persistente de 3 semanas.",
         enfermedad="Tos con expectoración blanquecina de 3 semanas de evolución, sin fiebre cuantificada. Refiere cansancio leve al esfuerzo.",
         examen="Paciente despierta, orientada. Murmullo vesicular pasa en ambos campos pulmonares, roncantes aislados en base derecha. Sin tirajes.",
         plan="Solicitar radiografía de tórax. Control en consultorio con resultado.",
         indicacion="Tos persistente de 3 semanas; descartar compromiso parenquimal pulmonar."),
    dict(dni="42678913", hora=("07:00", "07:20"), estudio="TC_CRANEO", cie10="R51X",
         triaje=dict(pulso=76, temperatura=36.6, presion_sistolica=132, presion_diastolica=84, frecuencia_cardiaca=76,
                     frecuencia_respiratoria=16, peso=78.0, talla=170.0, saturacion_o2=98.0),
         motivo="Cefalea recurrente de 2 semanas.",
         enfermedad="Cefalea holocraneana de 2 semanas, de predominio matutino, que no cede por completo con analgésicos comunes. Niega traumatismo.",
         examen="Despierto, orientado en tiempo, espacio y persona. Pupilas isocóricas fotorreactivas. Sin signos meníngeos ni déficit motor focal.",
         plan="Solicitar tomografía de cráneo. Control en consultorio con resultado.",
         indicacion="Cefalea recurrente de 2 semanas; descartar lesión estructural intracraneal."),
    dict(dni="45781236", hora=("08:00", "08:20"), estudio="RM_CEREBRO", cie10="R42X",
         triaje=dict(pulso=72, temperatura=36.5, presion_sistolica=118, presion_diastolica=74, frecuencia_cardiaca=72,
                     frecuencia_respiratoria=16, peso=58.0, talla=152.0, saturacion_o2=98.0),
         motivo="Episodios de mareo de 1 mes.",
         enfermedad="Episodios intermitentes de mareo de 1 mes de evolución, sin pérdida de conciencia. Refiere inestabilidad ocasional al caminar.",
         examen="Despierta, orientada. Pares craneales conservados. Romberg negativo. Marcha sin alteraciones al momento del examen.",
         plan="Solicitar resonancia magnética de cerebro. Control en consultorio con resultado.",
         indicacion="Mareo recurrente de 1 mes; evaluación de parénquima cerebral."),
]


def clave():
    base = [secrets.choice(string.ascii_uppercase), secrets.choice(string.ascii_lowercase),
            secrets.choice(string.digits), secrets.choice("!@#$%*-")]
    base += [secrets.choice(string.ascii_letters + string.digits) for _ in range(10)]
    secrets.SystemRandom().shuffle(base)
    return "".join(base)


def utc(hhmm, minutos=0):
    h, m = map(int, hhmm.split(":"))
    return datetime(FECHA.year, FECHA.month, FECHA.day, h + UTC_OFFSET_H, m) + timedelta(minutes=minutos)


async def central_rol_imagenologo():
    async with AsyncSessionLocal() as central:
        if not await central.scalar(select(SystemRole.id).where(SystemRole.name == "imagenologo")):
            central.add(SystemRole(name="imagenologo", label="Imagenólogo", panel="app", allowed_modules=None, is_active=True))
            await central.commit()
            print("SystemRole central 'imagenologo' creado")


async def empleado(db, dni, **campos):
    obj = await db.scalar(select(Empleado).where(Empleado.tenant_id == TID, Empleado.dni == dni))
    if obj:
        return obj
    base = await db.get(Empleado, EMPLEADO_PLANTILLA)
    obj = Empleado(tenant_id=TID, dni=dni, fecha_ingreso=date(2026, 9, 1), vinculo_laboral_codigo=base.vinculo_laboral_codigo,
                   tipo_trabajador_id=base.tipo_trabajador_id, departamento_id=base.departamento_id, modalidad=base.modalidad,
                   is_active=True, **campos)
    db.add(obj)
    await db.commit()
    print("Empleado creado:", obj.nombre_completo)
    return obj


async def cuenta(db, empleado_obj, perfil_id, username):
    existente = await db.scalar(select(User).where(User.username == username))
    if existente:
        return existente, None
    password = clave()
    data = UsuarioSigarhCreate(panel="app", empleado_id=empleado_obj.id, perfil_id=perfil_id, username=username,
                               email=f"{username}@hospitalreque.test", password=password)
    out = await hospital_users.guardar(db, TID, data, {"sub": "seed_flujo_imagenes_reque"})
    return await db.get(User, out["id"]), password


async def run():
    await central_rol_imagenologo()
    async with get_tenant_sessionmaker(DB_REQUE)() as db:
        # 1. Catálogo de estudios (SIGARH > Imagenología > Exámenes)
        examenes = {}
        for clave_estudio, datos in ESTUDIOS.items():
            ex = await db.scalar(select(ExamenImagenologia).where(ExamenImagenologia.tenant_id == TID, ExamenImagenologia.nombre == datos["nombre"]))
            if not ex:
                ex = ExamenImagenologia(tenant_id=TID, precio=0.0, requiere_contraste=False, is_active=True, **datos)
                db.add(ex)
                await db.commit()
                print("Estudio creado:", ex.nombre)
            examenes[clave_estudio] = ex.id

        # 2. Empleados de prueba
        prof = {p.codigo: p for p in (await db.scalars(select(Profesion).where(Profesion.tenant_id == TID, Profesion.codigo.in_(["MED", "TME"])))).all()}
        medico = await empleado(db, "00009981", nombres="RICARDO ANDRES", apellido_paterno="MONTALVO", apellido_materno="SANCHEZ",
            sexo="M", profesion_id=prof["MED"].id, grupo_ocupacional_id=prof["MED"].grupo_ocupacional_id, servicio_id=SERVICIO_MEDICINA,
            cargo_laboral="Medico Internista - Consulta Externa", numero_cmp="QA-CMP-IMG", habilitado_colegio=True)
        tecnologo = await empleado(db, "00009982", nombres="KARINA LIZBETH", apellido_paterno="HUAMAN", apellido_materno="TORRES",
            sexo="F", profesion_id=prof["TME"].id, grupo_ocupacional_id=prof["TME"].grupo_ocupacional_id, servicio_id=SERVICIO_APOYO_DX,
            cargo_laboral="Tecnologo Medico en Radiologia", numero_colegiatura="QA-CTMP-IMG", habilitado_colegio=True)

        # 3. Rol y perfil SIGARH de Imagenología (panel hospitalario)
        rol = await db.scalar(select(RolSistema).where(RolSistema.tenant_id == TID, RolSistema.codigo == "IMAGENOLOGIA"))
        if not rol:
            rol = RolSistema(tenant_id=TID, codigo="IMAGENOLOGIA", nombre="Imagenólogo", panel="app", tipo_usuario="imagenologo",
                             modulos_permitidos=json.dumps(["imagenes"]), grupos_ocupacionales_permitidos="[]", permisos_accion="[]", is_active=True)
            db.add(rol)
            await db.commit()
        perfil = await db.scalar(select(PerfilUsuario).where(PerfilUsuario.tenant_id == TID, PerfilUsuario.rol_sistema_id == rol.id))
        if not perfil:
            perfil = PerfilUsuario(tenant_id=TID, nombre="Imagenólogo", rol_sistema_id=rol.id, modulos_acceso=json.dumps(["imagenes"]), is_active=True)
            db.add(perfil)
            await db.commit()

        # 4. Cuentas del panel hospitalario
        user_medico, pass_medico = await cuenta(db, medico, PERFIL_MEDICO_CE, "medico.imagenes.qa")
        user_img, pass_img = await cuenta(db, tecnologo, perfil.id, "imagenologo.qa")
        pin = None
        if not user_medico.firma_pin_hash:
            pin = "".join(secrets.choice(string.digits) for _ in range(6))
            user_medico.firma_pin_hash = bcrypt.hashpw(pin.encode(), bcrypt.gensalt()).decode()
            await db.commit()
        medico_ctx = {"sub": str(user_medico.id), "tenant_id": str(TID), "name": user_medico.name, "role": "medico",
                      "empleado_id": str(medico.id)}

        # 5. Programación 25/09 06:00-09:00
        prog = await db.scalar(select(ProgramacionMedica).where(ProgramacionMedica.tenant_id == TID,
            ProgramacionMedica.medico_id == medico.id, ProgramacionMedica.fecha == FECHA))
        if not prog:
            await ce.create_programacion(db, TID, ProgramacionMedicaCreate(
                medico_id=medico.id, servicio_id=SERVICIO_MEDICINA, especialidad_id=ESP_MEDICINA_INTERNA, consultorio_id=CONSULTORIO,
                fecha=FECHA, turno="MAÑANA", hora_inicio="06:00", hora_fin="09:00", tiempo_promedio_atencion=20,
                descripcion="Consulta externa de Medicina Interna"))
            prog = await db.scalar(select(ProgramacionMedica).where(ProgramacionMedica.tenant_id == TID,
                ProgramacionMedica.medico_id == medico.id, ProgramacionMedica.fecha == FECHA))

        cie = {c.codigo_cie10: c.id for c in (await db.scalars(select(DiagnosticoCIE10).where(DiagnosticoCIE10.tenant_id == TID,
            DiagnosticoCIE10.codigo_cie10.in_([p["cie10"] for p in PACIENTES])))).all()}

        # 6. Flujo por paciente: cita -> confirmar -> triaje -> atención -> orden de imagen -> firma
        resumen = []
        for p in PACIENTES:
            paciente = await db.scalar(select(Patient).where(Patient.tenant_id == TID, Patient.dni == p["dni"]))
            cita = await db.scalar(select(Cita).where(Cita.programacion_medica_id == prog.id, Cita.patient_id == paciente.id, Cita.estado != "cancelada"))
            if not cita:
                await ce.create_cita(db, TID, CitaCreate(programacion_medica_id=prog.id, patient_id=paciente.id,
                    hora_inicio=p["hora"][0], hora_fin=p["hora"][1], tipo_consulta="Consulta externa - primera vez"))
                cita = await db.scalar(select(Cita).where(Cita.programacion_medica_id == prog.id, Cita.patient_id == paciente.id, Cita.estado != "cancelada"))
            if cita.estado == "separada":
                await ce.confirmar_cita(db, TID, cita.id)
            if not await db.scalar(select(Triaje.id).where(Triaje.cita_id == cita.id)):
                await ce.create_triaje(db, TID, cita.id, TriajeCreate(**p["triaje"]), None)
            if not await db.scalar(select(AtencionMedica.id).where(AtencionMedica.cita_id == cita.id)):
                await ce.create_atencion_medica(db, TID, cita.id, AtencionMedicaCreate(
                    motivo_consulta=p["motivo"], enfermedad_actual=p["enfermedad"], examen_clinico=p["examen"],
                    plan_tratamiento=p["plan"], destino_atencion="ALTA",
                    indicaciones_alta="Acudir al servicio de Imágenes con la orden generada. Regresar a control con el resultado o antes si presenta signos de alarma.",
                    observaciones="[SIMULACIÓN] Atención de prueba del flujo Consulta Externa -> Imágenes (Hospital Reque).",
                    diagnosticos=[{"diagnostico_cie10_id": cie[p["cie10"]], "tipo": "presuntivo"}],
                    antecedentes={k: NO_REFIERE for k in ce.ANTECEDENTES}, prestaciones=["IMAGEN"]), medico_ctx)
            atencion = await db.scalar(select(AtencionMedica).where(AtencionMedica.cita_id == cita.id))
            if not await db.scalar(select(OrdenImagen.id).where(OrdenImagen.atencion_medica_id == atencion.id)):
                await ce.create_orden_imagen(db, TID, cita.id, OrdenImagenCreate(
                    examen_ids=[examenes[p["estudio"]]], indicacion_clinica=p["indicacion"]), medico_ctx)
            if atencion.estado == "borrador":
                if not pin:
                    raise RuntimeError("La atención está en borrador y el PIN del médico ya existía: fírmela desde la UI.")
                await ce.firmar_atencion_medica(db, TID, cita.id, user=medico_ctx, pin=pin)

            # Fechas coherentes con la cita del 25/09 (el servicio sella con la hora real de ejecución).
            triaje = await db.scalar(select(Triaje).where(Triaje.cita_id == cita.id))
            atencion = await db.scalar(select(AtencionMedica).where(AtencionMedica.cita_id == cita.id))
            orden = await db.scalar(select(OrdenImagen).where(OrdenImagen.atencion_medica_id == atencion.id))
            inicio = p["hora"][0]
            cita.created_at = utc("06:00", -24 * 60)
            triaje.created_at = utc(inicio, -10)
            atencion.created_at = utc(inicio, 2)
            orden.created_at = utc(inicio, 12)
            atencion.firmado_at = utc(inicio, 18)
            await db.commit()
            resumen.append((paciente.full_name, p["dni"], inicio, orden.numero_orden, ESTUDIOS[p["estudio"]]["nombre"], orden.estado))

    print("\nFlujo simulado (25/09/2026):")
    for fila in resumen:
        print("  - {} (DNI {}) cita {} -> orden {} [{}] estado={}".format(*fila))
    print("\nCuentas del panel hospitalario (Reque):")
    if pass_medico:
        print(f"  Médico:      medico.imagenes.qa  /  {pass_medico}   PIN de firma: {pin}")
    if pass_img:
        print(f"  Imagenólogo: imagenologo.qa      /  {pass_img}")


if __name__ == "__main__":
    asyncio.run(run())
