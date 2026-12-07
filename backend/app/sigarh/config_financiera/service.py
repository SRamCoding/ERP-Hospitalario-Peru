import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.sigarh.config_financiera.models import Seguro, PlanSeguro, Caja, Tarifario


class ReglaNegocioError(Exception):
    pass


async def _validar_cajero(db: AsyncSession, tenant_id: uuid.UUID, cajero_id) -> None:
    # Caja.cajero_id no tiene ForeignKey en el modelo y se guardaba sin
    # comprobar nada -- un UUID inexistente (o de otro hospital) quedaba
    # almacenado tal cual, y el selector del frontend solo filtra
    # empleados reales: no protege contra una peticion mandada directo a
    # la API.
    if cajero_id is None:
        return
    from app.sigarh.rrhh.models import Empleado
    existe = await db.scalar(select(Empleado.id).where(Empleado.id == cajero_id, Empleado.tenant_id == tenant_id))
    if not existe:
        raise ReglaNegocioError("El cajero indicado no existe en este hospital.")


# ─── Helper ───────────────────────────────────────────────────────────────────

async def _obtener(db: AsyncSession, modelo, id: uuid.UUID, tenant_id: uuid.UUID):
    result = await db.execute(
        select(modelo).where(modelo.id == id, modelo.tenant_id == tenant_id)
    )
    return result.scalar_one_or_none()


# ─── Seguros ──────────────────────────────────────────────────────────────────

async def listar_seguros(db: AsyncSession, tenant_id: uuid.UUID) -> list[Seguro]:
    result = await db.execute(
        select(Seguro)
        .options(selectinload(Seguro.planes))
        .where(Seguro.tenant_id == tenant_id)
        .order_by(Seguro.nombre)
    )
    return result.scalars().all()


async def obtener_seguro(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> Seguro | None:
    result = await db.execute(
        select(Seguro)
        .options(selectinload(Seguro.planes))
        .where(Seguro.id == id, Seguro.tenant_id == tenant_id)
    )
    return result.scalar_one_or_none()


async def crear_seguro(db: AsyncSession, tenant_id: uuid.UUID, data) -> Seguro:
    planes_data = data.planes
    seguro_dict = data.model_dump(exclude={"planes"})
    seguro = Seguro(tenant_id=tenant_id, **seguro_dict)
    db.add(seguro)
    await db.flush()

    for plan_data in planes_data:
        plan = PlanSeguro(seguro_id=seguro.id, **plan_data.model_dump())
        db.add(plan)

    await db.commit()
    await db.refresh(seguro)
    return seguro


async def actualizar_seguro(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> Seguro | None:
    seguro = await obtener_seguro(db, id, tenant_id)
    if not seguro:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(seguro, field, value)
    await db.commit()
    await db.refresh(seguro)
    return seguro


async def eliminar_seguro(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    seguro = await obtener_seguro(db, id, tenant_id)
    if not seguro:
        return False
    await db.delete(seguro)
    await db.commit()
    return True


# ─── Planes de Seguro ─────────────────────────────────────────────────────────

async def agregar_plan(db: AsyncSession, tenant_id: uuid.UUID, seguro_id: uuid.UUID, data) -> PlanSeguro | None:
    """None si el seguro no existe o no pertenece a este hospital.

    PlanSeguro no tiene tenant_id propio: su aislamiento depende por completo
    de que seguro_id sí sea del hospital que hace la solicitud.
    """
    seguro = await obtener_seguro(db, seguro_id, tenant_id)
    if not seguro:
        return None
    plan = PlanSeguro(seguro_id=seguro_id, **data.model_dump())
    db.add(plan)
    await db.commit()
    await db.refresh(plan)
    return plan


async def eliminar_plan(db: AsyncSession, tenant_id: uuid.UUID, seguro_id: uuid.UUID, plan_id: uuid.UUID) -> bool:
    result = await db.execute(
        select(PlanSeguro)
        .join(Seguro, Seguro.id == PlanSeguro.seguro_id)
        .where(PlanSeguro.id == plan_id, PlanSeguro.seguro_id == seguro_id, Seguro.tenant_id == tenant_id)
    )
    plan = result.scalar_one_or_none()
    if not plan:
        return False
    await db.delete(plan)
    await db.commit()
    return True


# ─── Cajas ────────────────────────────────────────────────────────────────────

async def _serializar_cajas(db: AsyncSession, tenant_id: uuid.UUID, items: list[Caja]) -> list[dict]:
    if not items:
        return []
    from app.sigarh.rrhh.models import Empleado
    cajero_ids = {i.cajero_id for i in items if i.cajero_id}
    cajeros = {}
    if cajero_ids:
        # nombre_completo es una @property de Python, no una columna SQL --
        # no se puede seleccionar en una consulta (ArgumentError). Se trae
        # el empleado completo y se arma el nombre en Python.
        rows = (await db.execute(select(Empleado).where(
            Empleado.tenant_id == tenant_id, Empleado.id.in_(cajero_ids)))).scalars().all()
        cajeros = {e.id: e.nombre_completo for e in rows}
    return [{**_cols(i), "cajero_nombre": cajeros.get(i.cajero_id)} for i in items]


async def listar_cajas(db: AsyncSession, tenant_id: uuid.UUID) -> list[dict]:
    result = await db.execute(
        select(Caja)
        .where(Caja.tenant_id == tenant_id)
        .order_by(Caja.nombre)
    )
    return await _serializar_cajas(db, tenant_id, result.scalars().all())


async def obtener_caja(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> dict | None:
    item = await _obtener(db, Caja, id, tenant_id)
    if not item:
        return None
    return (await _serializar_cajas(db, tenant_id, [item]))[0]


async def crear_caja(db: AsyncSession, tenant_id: uuid.UUID, data) -> dict:
    await _validar_cajero(db, tenant_id, data.cajero_id)
    item = Caja(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return (await _serializar_cajas(db, tenant_id, [item]))[0]


async def actualizar_caja(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    item = await _obtener(db, Caja, id, tenant_id)
    if not item:
        return None
    cambios = data.model_dump(exclude_unset=True)
    if "cajero_id" in cambios:
        await _validar_cajero(db, tenant_id, cambios["cajero_id"])
    for field, value in cambios.items():
        setattr(item, field, value)
    await db.commit()
    await db.refresh(item)
    return (await _serializar_cajas(db, tenant_id, [item]))[0]


async def eliminar_caja(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    item = await _obtener(db, Caja, id, tenant_id)
    if not item:
        return False
    await db.delete(item)
    await db.commit()
    return True


# ─── Tarifario ────────────────────────────────────────────────────────────────

def _cols(obj) -> dict:
    return {c.name: getattr(obj, c.name) for c in obj.__table__.columns}


async def _serializar_tarifas(db: AsyncSession, items: list[Tarifario]) -> list[dict]:
    if not items:
        return []
    seguro_ids = {i.seguro_id for i in items if i.seguro_id}
    seguros = {}
    if seguro_ids:
        rows = (await db.execute(select(Seguro.id, Seguro.nombre).where(Seguro.id.in_(seguro_ids)))).all()
        seguros = {r.id: r.nombre for r in rows}
    return [{**_cols(i), "seguro_nombre": seguros.get(i.seguro_id)} for i in items]


async def listar_tarifario(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    tipo_servicio: str | None = None,
    seguro_id: uuid.UUID | None = None,
    especialidad_id: uuid.UUID | None = None,
) -> list[dict]:
    query = select(Tarifario).where(Tarifario.tenant_id == tenant_id)
    if tipo_servicio:
        query = query.where(Tarifario.tipo_servicio == tipo_servicio)
    if seguro_id:
        query = query.where(Tarifario.seguro_id == seguro_id)
    if especialidad_id:
        query = query.where(Tarifario.especialidad_id == especialidad_id)
    query = query.order_by(Tarifario.descripcion_servicio)
    result = await db.execute(query)
    return await _serializar_tarifas(db, result.scalars().all())


async def obtener_tarifa(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> dict | None:
    item = await _obtener(db, Tarifario, id, tenant_id)
    if not item:
        return None
    return (await _serializar_tarifas(db, [item]))[0]


async def _validar_referencias_tarifa(db: AsyncSession, tenant_id: uuid.UUID, seguro_id, especialidad_id) -> None:
    # Mismo problema que _validar_cajero(): seguro_id/especialidad_id tienen
    # ForeignKey en el modelo, pero la FK solo comprueba que el id exista en
    # la tabla -- no que sea de este tenant. Un id de otro hospital (misma
    # BD fisica) o un UUID inexistente pasaba sin problema y terminaba, en
    # el caso del inexistente, en un IntegrityError crudo (500) al hacer
    # commit.
    if seguro_id is not None:
        from app.sigarh.config_financiera.models import Seguro
        existe = await db.scalar(select(Seguro.id).where(Seguro.id == seguro_id, Seguro.tenant_id == tenant_id))
        if not existe:
            raise ReglaNegocioError("El seguro indicado no existe en este hospital.")
    if especialidad_id is not None:
        from app.sigarh.rrhh.models import Especialidad
        existe = await db.scalar(select(Especialidad.id).where(Especialidad.id == especialidad_id, Especialidad.tenant_id == tenant_id))
        if not existe:
            raise ReglaNegocioError("La especialidad indicada no existe en este hospital.")


async def crear_tarifa(db: AsyncSession, tenant_id: uuid.UUID, data) -> dict:
    await _validar_referencias_tarifa(db, tenant_id, data.seguro_id, data.especialidad_id)
    item = Tarifario(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return (await _serializar_tarifas(db, [item]))[0]


async def actualizar_tarifa(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    item = await _obtener(db, Tarifario, id, tenant_id)
    if not item:
        return None
    cambios = data.model_dump(exclude_unset=True)
    if "seguro_id" in cambios or "especialidad_id" in cambios:
        await _validar_referencias_tarifa(
            db, tenant_id,
            cambios.get("seguro_id", item.seguro_id), cambios.get("especialidad_id", item.especialidad_id),
        )
    for field, value in cambios.items():
        setattr(item, field, value)
    await db.commit()
    await db.refresh(item)
    return (await _serializar_tarifas(db, [item]))[0]


async def eliminar_tarifa(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    item = await _obtener(db, Tarifario, id, tenant_id)
    if not item:
        return False
    await db.delete(item)
    await db.commit()
    return True