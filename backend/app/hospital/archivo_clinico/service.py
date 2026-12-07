import uuid
from sqlalchemy import func, or_, select, cast, String
from sqlalchemy.ext.asyncio import AsyncSession
from app.hospital.archivo_clinico.models import ClinicalRecord, ClinicalRecordMovement
from app.hospital.admision.models import Patient
from app.auth.models import User, PerfilHospital
from app.sigarh.rrhh.models import Empleado
from app.sigarh.mantenimiento.models import PerfilUsuario


def _historias(tenant_id: uuid.UUID):
    return select(ClinicalRecord, Patient).join(
        Patient, Patient.id == ClinicalRecord.patient_id
    ).where(Patient.tenant_id == tenant_id)


def _historia_out(record, patient):
    return {
        "id": record.id, "patient_id": patient.id,
        "patient_name": " ".join(filter(None, [patient.last_name_paterno,
            patient.last_name_materno, patient.first_name, patient.second_name])),
        "document_type": patient.document_type, "document_number": patient.dni,
        "record_number": record.record_number, "location": record.location,
        "is_digitized": record.is_digitized, "updated_at": record.updated_at,
    }


async def list_historias(db: AsyncSession, tenant_id: uuid.UUID, q: str | None,
                        location: str | None, is_digitized: bool | None,
                        page: int, page_size: int):
    query = _historias(tenant_id)
    for term in (q or "").split():
        query = query.where(or_(*[
            column.icontains(term, autoescape=True) for column in (
                ClinicalRecord.record_number, cast(ClinicalRecord.previous_record_numbers, String), Patient.dni, Patient.first_name,
                Patient.second_name, Patient.last_name_paterno, Patient.last_name_materno,
            )
        ]))
    if location and location.strip():
        query = query.where(ClinicalRecord.location.icontains(location.strip(), autoescape=True))
    if is_digitized is not None:
        query = query.where(ClinicalRecord.is_digitized == is_digitized)
    total = await db.scalar(select(func.count()).select_from(query.subquery()))
    rows = await db.execute(query.order_by(ClinicalRecord.record_number, ClinicalRecord.id)
                            .offset((page - 1) * page_size).limit(page_size))
    return {"items": [_historia_out(r, p) for r, p in rows.all()],
            "total": total, "page": page, "page_size": page_size}


async def list_movimientos(db: AsyncSession, tenant_id: uuid.UUID, record_id: uuid.UUID,
                           page: int, page_size: int):
    row = (await db.execute(_historias(tenant_id).where(ClinicalRecord.id == record_id))).first()
    if row is None:
        return None
    query = select(ClinicalRecordMovement).join(
        ClinicalRecord, ClinicalRecord.id == ClinicalRecordMovement.clinical_record_id
    ).join(Patient, Patient.id == ClinicalRecord.patient_id).where(
        Patient.tenant_id == tenant_id, ClinicalRecord.id == record_id
    )
    total = await db.scalar(select(func.count()).select_from(query.subquery()))
    result = await db.execute(query.order_by(ClinicalRecordMovement.created_at.desc(),
        ClinicalRecordMovement.id.desc()).offset((page - 1) * page_size).limit(page_size))
    return {"historia": _historia_out(*row), "items": result.scalars().all(),
            "total": total, "page": page, "page_size": page_size}


async def set_digitalizada(db: AsyncSession, tenant_id: uuid.UUID,
                           record_id: uuid.UUID, is_digitized: bool):
    row = (await db.execute(_historias(tenant_id).where(ClinicalRecord.id == record_id)
                           .with_for_update(of=ClinicalRecord))).first()
    if row is None:
        return None
    record, patient = row
    record.is_digitized = is_digitized
    await db.flush()
    return _historia_out(record, patient)


async def list_personal_archivo(db: AsyncSession, tenant_id: uuid.UUID):
    # Personal de Archivo = cuentas panel='app' con role='archivo' en este
    # hospital. Mismo motivo que en Seguridad: User.tenant_id no se llena para
    # panel='app' -- SIGARH > Mantenimiento > Usuarios las crea directo en la
    # BD fisica del hospital, donde esa columna es redundante (el aislamiento
    # ya lo da la BD). `tenant_id` se mantiene en la firma por consistencia
    # con el resto del modulo, aunque esta consulta no lo necesite.
    query = (select(User, Empleado, PerfilUsuario, PerfilHospital)
        .outerjoin(Empleado, Empleado.id == User.empleado_id)
        .outerjoin(PerfilUsuario, PerfilUsuario.id == User.perfil_usuario_id)
        .outerjoin(PerfilHospital, PerfilHospital.id == User.perfil_hospital_id)
        .where(User.panel == "app", User.role == "archivo")
        .order_by(User.name))
    rows = (await db.execute(query)).all()
    return [{
        "id": u.id, "name": u.name, "email": u.email, "role": u.role, "is_active": u.is_active,
        "empleado_id": empleado.id if empleado else None,
        "empleado_nombre": empleado.nombre_completo if empleado else None,
        "empleado_dni": empleado.dni if empleado else None,
        "perfil_nombre": (perfil.nombre if perfil else perfil_legacy.nombre if perfil_legacy else None),
        "created_at": u.created_at,
    } for u, empleado, perfil, perfil_legacy in rows]


# --- Digitalización de HC (sistema externo de escaneo + OCR) ---

def _doc_out(doc, con_imagen=False):
    data = {k: getattr(doc, k) for k in ("id", "sistema_origen", "referencia_externa", "identificador_paciente",
        "tipo_documento", "fecha_documento", "pagina", "texto", "sha256", "importado_por", "created_at")}
    data["tiene_imagen"] = bool(doc.imagen)
    if con_imagen:
        data["imagen"] = doc.imagen
    return data


def _identificadores(record, patient) -> set[str]:
    # En Reque el N.° de HC es el DNI, pero no se asume: se aceptan ambos y los
    # N.° de HC anteriores (renumeraciones), nunca el de otro paciente.
    valores = {patient.dni, record.record_number, *(record.previous_record_numbers or [])}
    return {str(v).strip() for v in valores if v and str(v).strip()}


async def importar_digitalizacion(db: AsyncSession, tenant_id: uuid.UUID, record_id: uuid.UUID, user: dict):
    import hashlib
    from fastapi import HTTPException
    from app.core.image_upload import normalizar_imagen
    from app.hospital.archivo_clinico.digitalizacion import conector
    from app.hospital.archivo_clinico.models import HCDocumentoDigitalizado

    row = (await db.execute(_historias(tenant_id).where(ClinicalRecord.id == record_id)
                            .with_for_update(of=ClinicalRecord))).first()
    if row is None:
        return None
    record, patient = row
    ids = _identificadores(record, patient)
    fuente = conector()
    recibidos = await fuente.buscar(ids)
    if not recibidos:
        raise HTTPException(404, "El sistema de digitalización no tiene documentos para este paciente (DNI/HC "
                                 + ", ".join(sorted(ids)) + ")")
    existentes = set((await db.scalars(select(HCDocumentoDigitalizado.referencia_externa).where(
        HCDocumentoDigitalizado.tenant_id == tenant_id, HCDocumentoDigitalizado.sistema_origen == fuente.nombre))).all())
    actor = f"{(user.get('name') or 'Usuario')[:200]} ({user['sub']})"
    importados, duplicados, rechazados = [], 0, []
    for doc in recibidos:
        if doc.identificador_paciente not in ids:
            rechazados.append({"referencia": doc.referencia_externa, "motivo": "El identificador no corresponde a esta HC"})
            continue
        if doc.referencia_externa in existentes:
            duplicados += 1
            continue
        try:
            imagen = normalizar_imagen(doc.imagen_base64, max_bytes=5 * 1024 * 1024, max_dim=(1700, 2400),
                                       campo_label="la imagen escaneada", limite_legible="5 MB")
        except ValueError as exc:
            rechazados.append({"referencia": doc.referencia_externa, "motivo": str(exc)})
            continue
        huella = hashlib.sha256((doc.texto + "\n" + (imagen or "")).encode("utf-8")).hexdigest()
        nuevo = HCDocumentoDigitalizado(tenant_id=tenant_id, clinical_record_id=record.id, patient_id=patient.id,
            sistema_origen=fuente.nombre, referencia_externa=doc.referencia_externa,
            identificador_paciente=doc.identificador_paciente, tipo_documento=doc.tipo_documento,
            fecha_documento=doc.fecha_documento, pagina=doc.pagina, texto=doc.texto, imagen=imagen,
            sha256=huella, importado_por=actor)
        db.add(nuevo)
        existentes.add(doc.referencia_externa)
        importados.append(nuevo)
    if importados:
        record.is_digitized = True
    await db.flush()
    return {"sistema_origen": fuente.nombre, "recibidos": len(recibidos), "importados": len(importados),
            "duplicados": duplicados, "rechazados": rechazados, "historia": _historia_out(record, patient)}


async def list_documentos(db: AsyncSession, tenant_id: uuid.UUID, record_id: uuid.UUID, q: str | None):
    from app.hospital.archivo_clinico.models import HCDocumentoDigitalizado
    row = (await db.execute(_historias(tenant_id).where(ClinicalRecord.id == record_id))).first()
    if row is None:
        return None
    query = select(HCDocumentoDigitalizado).where(HCDocumentoDigitalizado.tenant_id == tenant_id,
                                                 HCDocumentoDigitalizado.clinical_record_id == record_id)
    for term in (q or "").split():
        query = query.where(or_(HCDocumentoDigitalizado.texto.icontains(term, autoescape=True),
                                HCDocumentoDigitalizado.tipo_documento.icontains(term, autoescape=True)))
    docs = (await db.scalars(query.order_by(HCDocumentoDigitalizado.fecha_documento.desc().nulls_last(),
        HCDocumentoDigitalizado.pagina, HCDocumentoDigitalizado.created_at))).all()
    return {"historia": _historia_out(*row), "items": [_doc_out(d) for d in docs]}


async def get_documento(db: AsyncSession, tenant_id: uuid.UUID, record_id: uuid.UUID, doc_id: uuid.UUID):
    from app.hospital.archivo_clinico.models import HCDocumentoDigitalizado
    doc = await db.scalar(select(HCDocumentoDigitalizado).where(HCDocumentoDigitalizado.id == doc_id,
        HCDocumentoDigitalizado.tenant_id == tenant_id, HCDocumentoDigitalizado.clinical_record_id == record_id))
    return _doc_out(doc, con_imagen=True) if doc else None
