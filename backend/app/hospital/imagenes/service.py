import uuid
from datetime import datetime
from decimal import Decimal
from fastapi import HTTPException
from sqlalchemy import select, func, or_, and_, delete
from sqlalchemy.dialects.postgresql import insert
from app.hospital.imagenes.models import ImagenCorrelativo, ImagenMovimiento, ImagenMovimientoItem
from app.hospital.consulta_externa.models import OrdenImagen, OrdenImagenItem, AtencionMedica, Cita, ProgramacionMedica
from app.hospital.admision.models import Patient, ClinicalRecord
from app.hospital.emergencia.models import AdmisionEmergencia
from app.sigarh.imagenologia.models import ExamenImagenologia
from app.sigarh.rrhh.models import Empleado, Especialidad
from app.sigarh.mantenimiento.models import Servicio
from app.sigarh.config_financiera.models import Seguro
from app.admin.auditoria.models import AuditLog


def actor(user):
    return f"{(user.get('name') or 'Usuario')[:210]} ({user['sub']})"


def columns(obj):
    return {c.name: getattr(obj, c.name) for c in obj.__table__.columns}


async def own(db, model, tid, obj_id, active=False, lock=False):
    q = select(model).where(model.id == obj_id, model.tenant_id == tid)
    if active:
        q = q.where(model.is_active.is_(True))
    if lock:
        q = q.with_for_update().execution_options(populate_existing=True)
    obj = (await db.execute(q)).scalar_one_or_none()
    if obj is None:
        raise HTTPException(404, detail="Registro no encontrado en este hospital")
    return obj


async def number(db, tid, kind):
    stmt = insert(ImagenCorrelativo).values(tenant_id=tid, tipo=kind, valor=1)
    stmt = stmt.on_conflict_do_update(index_elements=["tenant_id", "tipo"],
        set_={"valor": ImagenCorrelativo.valor + 1}).returning(ImagenCorrelativo.valor)
    n = await db.scalar(stmt)
    return f"{kind}-{tid.hex[:8]}-{n:08d}"


def order_query(tid):
    return (select(OrdenImagen, Patient, ClinicalRecord.record_number,
                   Empleado, Servicio.nombre, Especialidad.nombre, Cita)
        .outerjoin(AtencionMedica, and_(AtencionMedica.id == OrdenImagen.atencion_medica_id, AtencionMedica.tenant_id == tid))
        .outerjoin(Cita, and_(Cita.id == AtencionMedica.cita_id, Cita.tenant_id == tid))
        .outerjoin(ProgramacionMedica, and_(ProgramacionMedica.id == Cita.programacion_medica_id, ProgramacionMedica.tenant_id == tid))
        .join(Patient, and_(Patient.id == func.coalesce(OrdenImagen.patient_id, Cita.patient_id), Patient.tenant_id == tid))
        .outerjoin(ClinicalRecord, ClinicalRecord.patient_id == Patient.id)
        .outerjoin(Empleado, and_(Empleado.id == func.coalesce(OrdenImagen.medico_id, ProgramacionMedica.medico_id), Empleado.tenant_id == tid))
        .outerjoin(Servicio, and_(Servicio.id == func.coalesce(OrdenImagen.servicio_id, ProgramacionMedica.servicio_id), Servicio.tenant_id == tid))
        .outerjoin(Especialidad, and_(Especialidad.id == func.coalesce(OrdenImagen.especialidad_id, ProgramacionMedica.especialidad_id), Especialidad.tenant_id == tid))
        .where(OrdenImagen.tenant_id == tid))


def order_out(row):
    o, p, hc, medico, servicio, especialidad, cita = row
    return dict(columns(o), patient_id=p.id, paciente=p.full_name, dni=p.dni,
        historia=hc, sexo=p.gender, fecha_nacimiento=p.birth_date, telefono=p.phone,
        medico=medico.nombre_completo if medico else None,
        medico_id=medico.id if medico else o.medico_id, servicio=servicio,
        especialidad=especialidad, numero_cuenta=o.numero_cuenta or (cita.numero_cuenta if cita else None),
        fuente_financiamiento=o.fuente_financiamiento or (cita.fuente_financiamiento if cita else None))


def filtered_orders(q, f, movement=False):
    if f.get("q"):
        for term in f["q"].split():
            q = q.where(or_(*[c.icontains(term, autoescape=True) for c in
                (Patient.first_name, Patient.last_name_paterno, Patient.last_name_materno,
                 Patient.dni, ClinicalRecord.record_number, OrdenImagen.numero_orden)]))
    for key, col in (("historia", ClinicalRecord.record_number), ("cuenta", func.coalesce(OrdenImagen.numero_cuenta, Cita.numero_cuenta)),
                     ("apellido", Patient.last_name_paterno)):
        if f.get(key):
            q = q.where(col.icontains(f[key], autoescape=True))
    if f.get("tipos"):
        q = q.where(OrdenImagen.tipo_servicio.in_(f["tipos"]))
    if f.get("fecha"):
        q = q.where((ImagenMovimiento.fecha if movement else func.date(OrdenImagen.created_at)) == f["fecha"])
    if f.get("estado"):
        q = q.where((ImagenMovimiento.estado if movement else OrdenImagen.estado) == f["estado"])
    if f.get("numero"):
        q = q.where((ImagenMovimiento.numero if movement else OrdenImagen.numero_orden).icontains(f["numero"], autoescape=True))
    return q


async def paged(db, q, page, size):
    total = await db.scalar(select(func.count()).select_from(q.order_by(None).subquery()))
    rows = (await db.execute(q.offset((page-1)*size).limit(size))).all()
    return total, rows


async def list_orders(db, tid, f, page=1, size=20):
    q = filtered_orders(order_query(tid), f).order_by(OrdenImagen.created_at.desc(), OrdenImagen.id)
    total, rows = await paged(db, q, page, size)
    items = [order_out(r) for r in rows]
    # Estudios de cada orden en una sola consulta, para la bandeja de trabajo.
    estudios = {}
    if items:
        for orden_id, nombre, modalidad in (await db.execute(select(OrdenImagenItem.orden_id, ExamenImagenologia.nombre,
                ExamenImagenologia.modalidad).join(ExamenImagenologia, ExamenImagenologia.id == OrdenImagenItem.examen_id).where(
                OrdenImagenItem.orden_id.in_([i["id"] for i in items]), ExamenImagenologia.tenant_id == tid))).all():
            estudios.setdefault(orden_id, []).append({"nombre": nombre, "modalidad": modalidad})
    for i in items:
        i["estudios"] = estudios.get(i["id"], [])
    return {"items": items, "total": total, "page": page, "page_size": size}


async def order_detail(db, tid, oid):
    row = (await db.execute(order_query(tid).where(OrdenImagen.id == oid))).first()
    if not row:
        raise HTTPException(404, detail="Orden no encontrada")
    data = order_out(row)
    exams = (await db.execute(select(OrdenImagenItem, ExamenImagenologia).join(
        ExamenImagenologia, ExamenImagenologia.id == OrdenImagenItem.examen_id).where(
        OrdenImagenItem.orden_id == oid, ExamenImagenologia.tenant_id == tid))).all()
    data["items"] = [dict(columns(e), examen_id=e.id, item_id=i.id) for i, e in exams]
    data["movimiento_id"] = await db.scalar(select(ImagenMovimiento.id).where(ImagenMovimiento.tenant_id == tid, ImagenMovimiento.orden_id == oid))
    return data


async def create_order(db, tid, user, data):
    await own(db, Patient, tid, data.patient_id, active=True)
    await own(db, Servicio, tid, data.servicio_id, active=True)
    await own(db, Empleado, tid, data.medico_id, active=True)
    if data.especialidad_id:
        await own(db, Especialidad, tid, data.especialidad_id, active=True)
    if data.emergencia_id:
        adm = await own(db, AdmisionEmergencia, tid, data.emergencia_id)
        if adm.patient_id != data.patient_id or data.tipo_servicio != "EMERGENCIA":
            raise HTTPException(422, detail="La admisión de emergencia no corresponde al paciente y tipo de servicio")
    for eid in data.examen_ids:
        await own(db, ExamenImagenologia, tid, eid, active=True)
    obj = OrdenImagen(tenant_id=tid, numero_orden=await number(db, tid, "OI"),
        registrado_por=actor(user), **data.model_dump(exclude={"examen_ids"}))
    db.add(obj)
    await db.flush()
    for eid in data.examen_ids:
        db.add(OrdenImagenItem(orden_id=obj.id, examen_id=eid))
    await db.flush()
    return await order_detail(db, tid, obj.id)


async def make_items(db, tid, mid, items):
    for item in items:
        exam = await own(db, ExamenImagenologia, tid, item.examen_id, active=True)
        price = item.precio if item.precio is not None else Decimal(str(exam.precio)).quantize(Decimal("0.0001"))
        if price < 0:
            raise HTTPException(422, detail="El precio del catálogo no puede ser negativo")
        db.add(ImagenMovimientoItem(tenant_id=tid, movimiento_id=mid, examen_id=exam.id,
            codigo=exam.codigo, nombre=exam.nombre, modalidad=exam.modalidad, parte_cuerpo=exam.parte_cuerpo,
            cantidad=item.cantidad, precio=price))


async def save_movement(db, tid, user, data, mid=None):
    obj = await own(db, ImagenMovimiento, tid, mid, lock=True) if mid else None
    if obj and (obj.version != data.version or obj.estado != "agendado"):
        raise HTTPException(409, detail="Solo se puede editar un movimiento agendado sin cambios concurrentes")
    if obj and obj.orden_id != data.orden_id:
        raise HTTPException(422, detail="No puede cambiar la orden del movimiento")
    order = await own(db, OrdenImagen, tid, data.orden_id, lock=True)
    await order_detail(db, tid, order.id)  # Comprueba también el paciente vinculado.
    if not obj and order.estado != "pendiente":
        raise HTTPException(409, detail="La orden ya fue procesada o anulada")
    if not obj and await db.scalar(select(ImagenMovimiento.id).where(ImagenMovimiento.tenant_id == tid, ImagenMovimiento.orden_id == order.id)):
        raise HTTPException(409, detail="Esta orden ya tiene un movimiento")
    await own(db, Empleado, tid, data.tecnico_id, active=True)
    if data.medico_id:
        await own(db, Empleado, tid, data.medico_id, active=True)
        order.medico_id = data.medico_id
    requested = set((await db.scalars(select(OrdenImagenItem.examen_id).where(OrdenImagenItem.orden_id == order.id))).all())
    if not requested.issubset({i.examen_id for i in data.items}):
        raise HTTPException(422, detail="Debe incluir todos los estudios solicitados en la orden")
    columns(obj) if obj else None
    values = data.model_dump(exclude={"items", "version", "medico_id"})
    if not obj:
        obj = ImagenMovimiento(tenant_id=tid, numero=await number(db, tid, "MI"),
                            registrado_por=actor(user), **values)
        db.add(obj)
        await db.flush()
    else:
        for k, v in values.items():
            setattr(obj, k, v)
        obj.version += 1
        await db.execute(delete(ImagenMovimientoItem).where(ImagenMovimientoItem.tenant_id == tid, ImagenMovimientoItem.movimiento_id == obj.id))
    await make_items(db, tid, obj.id, data.items)
    if data.cuenta_nueva and not order.numero_cuenta:
        order.numero_cuenta = await number(db, tid, "CI")
    order.estado = "en_proceso"
    await db.flush()
    return await movement_detail(db, tid, obj.id)


async def list_movements(db, tid, f, page=1, size=20):
    q = order_query(tid).add_columns(ImagenMovimiento).join(ImagenMovimiento,
        and_(ImagenMovimiento.orden_id == OrdenImagen.id, ImagenMovimiento.tenant_id == tid))
    q = filtered_orders(q, f, True).order_by(ImagenMovimiento.fecha.desc(), ImagenMovimiento.created_at.desc(), ImagenMovimiento.id)
    total, rows = await paged(db, q, page, size)
    return {"items": [dict(order_out(r[:-1]), orden_id=r[0].id, **{
        "id": r[-1].id, "numero": r[-1].numero, "fecha": r[-1].fecha, "estado": r[-1].estado,
        "registrado_por": r[-1].registrado_por, "version": r[-1].version}) for r in rows],
        "total": total, "page": page, "page_size": size}


async def movement_detail(db, tid, mid):
    obj = await own(db, ImagenMovimiento, tid, mid)
    order = await order_detail(db, tid, obj.orden_id)
    items = (await db.scalars(select(ImagenMovimientoItem).where(ImagenMovimientoItem.tenant_id == tid,
        ImagenMovimientoItem.movimiento_id == mid).order_by(ImagenMovimientoItem.nombre))).all()
    staff = await own(db, Empleado, tid, obj.tecnico_id)
    return dict(columns(obj), orden=order, tecnico=staff.nombre_completo,
        items=[dict(columns(i), subtotal=i.precio*i.cantidad) for i in items],
        total=sum((i.precio*i.cantidad for i in items), Decimal("0")))


async def transition(db, tid, user, mid, action, data):
    obj = await own(db, ImagenMovimiento, tid, mid, lock=True)
    if obj.version != data.version:
        raise HTTPException(409, detail="El movimiento cambió. Actualice la pantalla")
    columns(obj)
    order = await own(db, OrdenImagen, tid, obj.orden_id, lock=True)
    if action == "tomar-estudio":
        if obj.estado != "agendado":
            raise HTTPException(409, detail="El estudio ya fue tomado o el movimiento está cerrado")
        obj.estado, obj.toma_at = "en_proceso", datetime.utcnow()
    elif action == "validar":
        if obj.estado != "en_proceso":
            raise HTTPException(409, detail="Debe registrar la toma del estudio antes de validar")
        items = (await db.scalars(select(ImagenMovimientoItem).where(ImagenMovimientoItem.tenant_id == tid,
            ImagenMovimientoItem.movimiento_id == mid))).all()
        if not items or any(not (i.hallazgos or "").strip() or not (i.impresion_diagnostica or "").strip() for i in items):
            raise HTTPException(422, detail="Registre hallazgos e impresión diagnóstica de todos los estudios antes de validar")
        obj.estado, obj.validado_at, obj.validado_por = "atendido", datetime.utcnow(), actor(user)
        order.estado = "completada"
    elif action == "anular":
        if obj.estado in ("anulado", "atendido"):
            raise HTTPException(409, detail="No se puede anular un movimiento cerrado")
        if not data.motivo:
            raise HTTPException(422, detail="Indique el motivo de anulación")
        obj.estado, obj.motivo_anulacion = "anulado", data.motivo
        order.estado = "anulada"
    else:
        raise HTTPException(404, detail="Acción no encontrada")
    obj.version += 1
    await db.flush()
    return await movement_detail(db, tid, mid)


async def save_informe(db, tid, user, mid, data):
    obj = await own(db, ImagenMovimiento, tid, mid, lock=True)
    if obj.estado != "en_proceso" or obj.version != data.version:
        raise HTTPException(409, detail="Solo se puede editar el informe en proceso; actualice si hubo cambios")
    ids = [i.item_id for i in data.items]
    if len(ids) != len(set(ids)):
        raise HTTPException(422, detail="No repita el informe del mismo estudio")
    before = {}
    for item in data.items:
        target = await own(db, ImagenMovimientoItem, tid, item.item_id)
        if target.movimiento_id != mid:
            raise HTTPException(404, detail="Estudio no encontrado en este movimiento")
        before[str(target.id)] = {"tecnica": target.tecnica, "hallazgos": target.hallazgos,
            "impresion_diagnostica": target.impresion_diagnostica}
        target.tecnica, target.hallazgos, target.impresion_diagnostica = item.tecnica, item.hallazgos, item.impresion_diagnostica
    obj.version += 1
    await db.flush()
    return await movement_detail(db, tid, mid)


async def catalogs(db, tid, kind, q=""):
    models = {"examenes": ExamenImagenologia, "empleados": Empleado,
              "servicios": Servicio, "especialidades": Especialidad, "seguros": Seguro}
    model = models.get(kind)
    if model is None:
        raise HTTPException(404, detail="Catálogo no encontrado")
    query = select(model).where(model.tenant_id == tid, model.is_active.is_(True))
    if q:
        fields = [model.nombres, model.apellido_paterno, model.apellido_materno] if kind == "empleados" else [model.nombre]
        for term in q.split():
            query = query.where(or_(*[c.icontains(term, autoescape=True) for c in fields]))
    objs = (await db.scalars(query.order_by(model.id).limit(100))).all()
    if kind == "examenes":
        return [columns(x) for x in objs]
    return [{"id": x.id, "nombre": x.nombre_completo if kind == "empleados" else x.nombre} for x in objs]


async def patients(db, tid, q):
    query = select(Patient, ClinicalRecord.record_number).outerjoin(ClinicalRecord, ClinicalRecord.patient_id == Patient.id).where(Patient.tenant_id == tid)
    for term in q.split():
        query = query.where(or_(*[c.icontains(term, autoescape=True) for c in
            (Patient.dni, Patient.first_name, Patient.last_name_paterno, Patient.last_name_materno, ClinicalRecord.record_number)]))
    return [{"id": p.id, "nombre": p.full_name, "dni": p.dni, "historia": hc,
             "sexo": p.gender, "fecha_nacimiento": p.birth_date, "telefono": p.phone}
            for p, hc in (await db.execute(query.order_by(Patient.last_name_paterno, Patient.id).limit(30))).all()]


async def patient_history(db, tid, pid):
    await own(db, Patient, tid, pid)
    q = order_query(tid).add_columns(ImagenMovimiento, ImagenMovimientoItem).join(ImagenMovimiento,
        and_(ImagenMovimiento.orden_id == OrdenImagen.id, ImagenMovimiento.tenant_id == tid)).join(
        ImagenMovimientoItem, and_(ImagenMovimientoItem.movimiento_id == ImagenMovimiento.id, ImagenMovimientoItem.tenant_id == tid)
        ).where(Patient.id == pid).order_by(ImagenMovimiento.fecha.desc()).limit(200)
    return [{"fecha": r[-2].fecha, "movimiento": r[-2].numero, "examen": r[-1].nombre,
        "codigo": r[-1].codigo, "cuenta": order_out(r[:-2])["numero_cuenta"],
        "comprobante": r[-2].comprobante, "orden": r[0].numero_orden, "estado": r[-2].estado}
        for r in (await db.execute(q)).all()]


async def audits(db, tid, mid):
    # AuditLog es una tabla central (la escribe app/core/audit.py); nunca
    # vive en la BD fisica del hospital, asi que se consulta con su propia
    # sesion central, independiente de `db` (fisica para /app/*).
    await own(db, ImagenMovimiento, tid, mid)
    from app.core.database import AsyncSessionLocal
    async with AsyncSessionLocal() as central:
        rows = (await central.scalars(select(AuditLog).where(
            AuditLog.tenant_id == tid, AuditLog.model == "ImagenMovimiento", AuditLog.model_id == str(mid)
        ).order_by(AuditLog.created_at.desc()).limit(200))).all()
        return [columns(a) for a in rows]


async def _validador(db, tid, validado_por):
    """Quién validó el informe: validado_por guarda "Nombre (uuid de la cuenta)";
    de la cuenta se llega al empleado para su profesión y colegiatura."""
    import re
    from app.auth.models import User
    from app.sigarh.mantenimiento.models import Profesion
    m = re.search(r"\(([0-9a-f-]{36})\)\s*$", validado_por or "")
    if not m:
        return None
    user = await db.get(User, uuid.UUID(m.group(1)))
    emp = await db.scalar(select(Empleado).where(Empleado.id == user.empleado_id, Empleado.tenant_id == tid)) if user and user.empleado_id else None
    if not emp:
        return {"nombre": validado_por.rsplit(" (", 1)[0]}
    prof = await db.scalar(select(Profesion.nombre).where(Profesion.id == emp.profesion_id)) if emp.profesion_id else None
    num = emp.numero_cmp or emp.numero_colegiatura
    colegio = ("CMP " if emp.numero_cmp else "Colegiatura ") + num if num else None
    return {"nombre": emp.nombre_completo, "profesion": prof, "colegiatura": colegio}


async def movement_pdf(db, tid, mid, kind):
    from app.core.tenant_db import get_tenant_by_id
    from app.hospital.imagenes.pdf import ticket_pdf, informe_pdf
    d = await movement_detail(db, tid, mid)
    if kind == "informe" and d["estado"] != "atendido":
        raise HTTPException(409, detail="El informe se emite después de validar todos los estudios")
    tenant = await get_tenant_by_id(tid)
    if kind == "ticket":
        return ticket_pdf(d, tenant)
    return informe_pdf(d, tenant, await _validador(db, tid, d.get("validado_por")))


async def export_csv(db, tid, kind, f):
    import csv
    from io import StringIO
    if kind not in ("ordenes", "movimientos"):
        raise HTTPException(404, detail="Reporte no encontrado")
    loader = {"ordenes": list_orders, "movimientos": list_movements}[kind]
    result = await loader(db, tid, f, 1, 10001)
    if result["total"] > 10000:
        raise HTTPException(422, detail="Acote los filtros: el reporte admite hasta 10000 registros")
    keys = ["numero_orden", "numero", "fecha", "historia", "paciente", "numero_cuenta", "tipo_servicio",
            "servicio", "medico", "fuente_financiamiento", "estado", "registrado_por"]
    stream = StringIO()
    writer = csv.writer(stream)
    writer.writerow(keys)
    def safe(v):
        value = str(v) if v is not None else ""
        return "'" + value if value.lstrip().startswith(("=", "+", "-", "@", "\t", "\r")) else value
    for row in result["items"]:
        writer.writerow([safe(row.get(k)) for k in keys])
    return ("﻿" + stream.getvalue()).encode("utf-8")
