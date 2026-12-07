import uuid
from datetime import date, datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, text

from app.sigarh.nutricion.models import RacionNutricion, CambioTurnoNutricion


class ReglaNegocioError(Exception):
    pass


# ─── Raciones ─────────────────────────────────────────────────────────────────

async def listar_raciones(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    fecha: date | None = None,
    dependencia: str | None = None,
    entregado: bool | None = None,
    limit: int = 300,
    offset: int = 0,
) -> tuple[list[RacionNutricion], int]:
    limit = max(1, min(limit, 1000))
    query = select(RacionNutricion).where(RacionNutricion.tenant_id == tenant_id)
    if fecha:
        query = query.where(RacionNutricion.fecha == fecha)
    if dependencia and dependencia != "TODAS":
        query = query.where(RacionNutricion.dependencia == dependencia)
    if entregado is not None:
        query = query.where(RacionNutricion.entregado == entregado)
    total = await db.scalar(select(func.count()).select_from(query.subquery())) or 0
    query = query.order_by(RacionNutricion.created_at.desc(), RacionNutricion.id).offset(offset).limit(limit)
    result = await db.execute(query)
    return result.scalars().all(), total


async def buscar_racion_por_dni(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    dni: str,
    fecha: date,
) -> RacionNutricion | None:
    """Una misma persona puede tener varias raciones el mismo dia (desayuno,
    almuerzo, cena), asi que un match por dni+fecha no es unico -- de ahi
    que esto NO pueda usar scalar_one_or_none() (MultipleResultsFound).
    Prioriza la mas antigua aun NO entregada, para que el flujo de entrega
    (que busca solo por dni+fecha, sin pedir tipo_racion) vaya resolviendo
    una racion pendiente a la vez; si ya no queda ninguna pendiente,
    devuelve la mas reciente entregada (para mostrar su estado)."""
    pendiente = await db.scalar(
        select(RacionNutricion).where(
            RacionNutricion.tenant_id == tenant_id,
            RacionNutricion.dni == dni,
            RacionNutricion.fecha == fecha,
            RacionNutricion.entregado.is_(False),
        ).order_by(RacionNutricion.created_at.asc()).limit(1)
    )
    if pendiente:
        return pendiente
    return await db.scalar(
        select(RacionNutricion).where(
            RacionNutricion.tenant_id == tenant_id,
            RacionNutricion.dni == dni,
            RacionNutricion.fecha == fecha,
        ).order_by(RacionNutricion.created_at.desc()).limit(1)
    )


async def _racion_duplicada(db: AsyncSession, tenant_id: uuid.UUID, dni: str, fecha: date, tipo_racion: str) -> bool:
    return bool(await db.scalar(
        select(func.count()).select_from(RacionNutricion).where(
            RacionNutricion.tenant_id == tenant_id,
            RacionNutricion.dni == dni,
            RacionNutricion.fecha == fecha,
            RacionNutricion.tipo_racion == tipo_racion,
        )
    ))


async def crear_racion(db: AsyncSession, tenant_id: uuid.UUID, data) -> RacionNutricion:
    # Serializa comprobación e inserción incluso cuando la fila aún no existe.
    await db.execute(text("SELECT pg_advisory_xact_lock(hashtextextended(:clave, 0))"),
                     {"clave": f"racion:{tenant_id}:{data.dni}:{data.fecha}:{data.tipo_racion}"})
    # Sin este chequeo, la misma persona podia quedar registrada dos veces
    # para el mismo tipo de racion el mismo dia (doble clic, "corregir" un
    # error creando una fila nueva en vez de editar la existente, o dos
    # personas registrando al mismo empleado sin saber que la otra ya lo
    # hizo) -- el flujo de Entrega (buscar_racion_por_dni) no distingue esos
    # duplicados, asi que la cocina podia terminar entregando dos bandejas
    # del mismo tipo a la misma persona en el mismo dia.
    if await _racion_duplicada(db, tenant_id, data.dni, data.fecha, data.tipo_racion):
        raise ReglaNegocioError(
            f"Ya existe una ración de {data.tipo_racion} para el DNI {data.dni} en esta fecha."
        )
    item = RacionNutricion(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


async def actualizar_racion(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> RacionNutricion | None:
    result = await db.execute(
        select(RacionNutricion).where(RacionNutricion.id == id, RacionNutricion.tenant_id == tenant_id)
    )
    item = result.scalar_one_or_none()
    if not item:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.commit()
    await db.refresh(item)
    return item


async def entregar_racion(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> RacionNutricion | None:
    result = await db.execute(
        select(RacionNutricion)
        .where(RacionNutricion.id == id, RacionNutricion.tenant_id == tenant_id)
        .with_for_update()
    )
    item = result.scalar_one_or_none()
    if not item:
        return None
    if item.entregado:
        raise ReglaNegocioError("La ración ya fue entregada")
    item.entregado = True
    item.fecha_entrega = datetime.utcnow()
    await db.commit()
    await db.refresh(item)
    return item


async def eliminar_racion(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    result = await db.execute(
        select(RacionNutricion).where(RacionNutricion.id == id, RacionNutricion.tenant_id == tenant_id).with_for_update()
    )
    item = result.scalar_one_or_none()
    if not item:
        return False
    if item.entregado:
        # Sin esto, borrar fisicamente una racion ya entregada alteraba
        # retroactivamente los reportes diarios (reporte_por_fecha() cuenta
        # filas existentes) -- una entrega que de verdad ocurrio dejaba de
        # existir en el historial, en vez de quedar registrada como tal.
        raise ReglaNegocioError("No se puede eliminar una ración ya entregada.")
    await db.delete(item)
    await db.commit()
    return True


async def reporte_por_fecha(db: AsyncSession, tenant_id: uuid.UUID, fecha: date) -> dict:
    base = select(RacionNutricion).where(RacionNutricion.tenant_id == tenant_id, RacionNutricion.fecha == fecha)
    items = (await db.execute(base)).scalars().all()

    por_tipo: dict[str, dict[str, int]] = {}
    por_dependencia: dict[str, dict[str, int]] = {}
    total = entregadas = 0
    for r in items:
        total += 1
        if r.entregado:
            entregadas += 1
        t = por_tipo.setdefault(r.tipo_racion, {"total": 0, "entregadas": 0})
        t["total"] += 1
        t["entregadas"] += 1 if r.entregado else 0
        d = por_dependencia.setdefault(r.dependencia, {"total": 0, "entregadas": 0})
        d["total"] += 1
        d["entregadas"] += 1 if r.entregado else 0

    return {
        "fecha": str(fecha),
        "total": total,
        "entregadas": entregadas,
        "pendientes": total - entregadas,
        "por_tipo_racion": por_tipo,
        "por_dependencia": por_dependencia,
    }


# ─── Cambios de Turno ─────────────────────────────────────────────────────────

async def listar_cambios_turno(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    fecha: date | None = None,
) -> list[CambioTurnoNutricion]:
    query = select(CambioTurnoNutricion).where(CambioTurnoNutricion.tenant_id == tenant_id)
    if fecha:
        query = query.where(CambioTurnoNutricion.fecha == fecha)
    query = query.order_by(CambioTurnoNutricion.fecha.desc())
    result = await db.execute(query)
    return result.scalars().all()


async def crear_cambio_turno(db: AsyncSession, tenant_id: uuid.UUID, data) -> CambioTurnoNutricion:
    item = CambioTurnoNutricion(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


async def eliminar_cambio_turno(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    result = await db.execute(
        select(CambioTurnoNutricion).where(CambioTurnoNutricion.id == id, CambioTurnoNutricion.tenant_id == tenant_id)
    )
    item = result.scalar_one_or_none()
    if not item:
        return False
    await db.delete(item)
    await db.commit()
    return True
