# backend/app/sigarh/notificaciones/service.py
import uuid
import logging
from datetime import datetime, timedelta
from sqlalchemy import select, func, delete, or_
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.sigarh.notificaciones.models import NotificacionSigarh, NotificacionSigarhLectura

logger = logging.getLogger(__name__)

RETENCION_SIGARH = timedelta(days=180)


def _filtro_visibilidad(active_modules: list[str]):
    """Mismo criterio que permiso_incluye() (app/tenants/modulos/submodulos.py)
    pero expresado en SQL: modulo IS NULL (general) O el codigo exacto esta
    en los activos O su modulo padre (split_part antes del primer punto) lo
    esta -- se resuelve en la base en vez de traer TODOS los ids+modulo de
    la tabla a Python antes de paginar, que antes recorria el historial
    completo en cada consulta de listar_notificaciones/contar_no_leidas."""
    return or_(
        NotificacionSigarh.modulo.is_(None),
        NotificacionSigarh.modulo.in_(active_modules),
        func.split_part(NotificacionSigarh.modulo, ".", 1).in_(active_modules),
    )


async def crear_notificacion_sigarh(
    db: AsyncSession, titulo: str, cuerpo: str | None = None, nivel: str = "info", link: str | None = None,
    modulo: str | None = None,
) -> None:
    """A diferencia de admin (crear_notificacion en app/admin/notificaciones/
    service.py), que abre su PROPIA sesion central nueva, aca se reusa la
    sesion `db` que ya trae el llamador -- esa sesion YA esta resuelta a la
    BD FISICA del hospital correcto (ver get_db()/_bd_fisica_sigarh), y no
    hay forma de reabrir "la sesion de este hospital" desde un sessionmaker
    fijo como si fuera la central. Solo se hace flush (no commit): el
    commit final lo hace get_db() al terminar la request, junto con el
    resto de la operacion -- una notificacion nunca debe forzar un commit
    parcial de un cambio de negocio que todavia no termino de validarse."""
    # El add()+flush() va dentro de un SAVEPOINT (begin_nested): si el flush
    # falla (ej. una violacion de constraint), Postgres deja la transaccion
    # en curso "abortada" hasta que algo la revierta -- sin el SAVEPOINT, el
    # except de abajo atrapaba la excepcion y seguia como si nada, pero el
    # commit() real de la operacion de negocio (hecho por el llamador, mas
    # tarde) fallaba igual con "current transaction is aborted", perdiendo
    # TAMBIEN el cambio de negocio que la notificacion solo debia acompañar.
    # Con el SAVEPOINT, un fallo aca revierte unicamente este INSERT y la
    # sesion queda intacta para que el resto de la operacion pueda seguir.
    try:
        async with db.begin_nested():
            db.add(NotificacionSigarh(titulo=titulo, cuerpo=cuerpo, nivel=nivel, link=link, modulo=modulo))
            await db.flush()
    except Exception:
        logger.exception("No se pudo crear la notificacion SIGARH: %s", titulo)


async def listar_notificaciones(
    db: AsyncSession, usuario_id: uuid.UUID, limit: int = 20, offset: int = 0,
    active_modules: list[str] | None = None,
) -> tuple[list[dict], int]:
    base = select(NotificacionSigarh)
    total_q = select(func.count()).select_from(NotificacionSigarh)
    if active_modules is not None:
        base = base.where(_filtro_visibilidad(active_modules))
        total_q = total_q.where(_filtro_visibilidad(active_modules))
    total = await db.scalar(total_q) or 0
    result = await db.execute(
        base.order_by(NotificacionSigarh.created_at.desc()).limit(limit).offset(offset)
    )
    items = result.scalars().all()
    if not items:
        return [], total
    leidas = set((await db.execute(
        select(NotificacionSigarhLectura.notificacion_id).where(
            NotificacionSigarhLectura.usuario_id == usuario_id,
            NotificacionSigarhLectura.notificacion_id.in_([i.id for i in items]),
        )
    )).scalars().all())
    return [
        {
            "id": i.id, "titulo": i.titulo, "cuerpo": i.cuerpo, "nivel": i.nivel,
            "link": i.link, "created_at": i.created_at, "is_read": i.id in leidas,
        }
        for i in items
    ], total


async def contar_no_leidas(
    db: AsyncSession, usuario_id: uuid.UUID, active_modules: list[str] | None = None,
) -> int:
    query = select(func.count()).select_from(NotificacionSigarh).where(
        ~NotificacionSigarh.id.in_(
            select(NotificacionSigarhLectura.notificacion_id).where(
                NotificacionSigarhLectura.usuario_id == usuario_id
            )
        )
    )
    if active_modules is not None:
        query = query.where(_filtro_visibilidad(active_modules))
    return await db.scalar(query) or 0


async def marcar_leida(db: AsyncSession, notif_id: uuid.UUID, usuario_id: uuid.UUID) -> bool:
    notif = await db.get(NotificacionSigarh, notif_id)
    if not notif:
        return False
    stmt = pg_insert(NotificacionSigarhLectura).values(
        notificacion_id=notif_id, usuario_id=usuario_id
    ).on_conflict_do_nothing(index_elements=["notificacion_id", "usuario_id"])
    await db.execute(stmt)
    await db.commit()
    return True


async def marcar_todas_leidas(db: AsyncSession, usuario_id: uuid.UUID) -> None:
    pendientes = (await db.execute(
        select(NotificacionSigarh.id).where(
            ~NotificacionSigarh.id.in_(
                select(NotificacionSigarhLectura.notificacion_id).where(
                    NotificacionSigarhLectura.usuario_id == usuario_id
                )
            )
        )
    )).scalars().all()
    if pendientes:
        # on_conflict_do_nothing: dos peticiones simultaneas de "marcar
        # todas" del mismo usuario pueden calcular el mismo `pendientes`
        # antes de que la otra confirme -- sin esto, la segunda violaria
        # la restriccion unica (notificacion_id, usuario_id).
        stmt = pg_insert(NotificacionSigarhLectura).on_conflict_do_nothing(
            index_elements=["notificacion_id", "usuario_id"]
        )
        await db.execute(stmt, [
            {"notificacion_id": nid, "usuario_id": usuario_id} for nid in pendientes
        ])
    await db.commit()


async def purgar_notificaciones_antiguas(db: AsyncSession, retencion: timedelta = RETENCION_SIGARH) -> int:
    """Borra notificaciones SIGARH (de UN hospital, `db` ya resuelto a su
    BD fisica) con mas de `retencion` de antiguedad. A diferencia de las
    notificaciones admin (que solo purgan las ya leidas), aca no hay un
    "leida por todos" bien definido -- el contenido es compartido y la
    lectura es por usuario (NotificacionSigarhLectura); purgar solo por
    antiguedad, sin mirar lecturas, es el criterio que si tiene sentido
    para una bandeja de eventos del sistema. Las filas de
    NotificacionSigarhLectura asociadas se borran solas por
    ondelete=CASCADE."""
    limite = datetime.utcnow() - retencion
    resultado = await db.execute(delete(NotificacionSigarh).where(NotificacionSigarh.created_at < limite))
    await db.commit()
    return resultado.rowcount or 0


async def purgar_notificaciones_antiguas_todos_los_hospitales(retencion: timedelta = RETENCION_SIGARH) -> dict:
    """Corre la purga contra la base fisica de CADA hospital con
    database_name propio -- notificaciones_sigarh no vive en la central,
    asi que un `purgar_notificaciones_antiguas()` suelto contra
    AsyncSessionLocal nunca la habria tocado. Sigue con el resto si un
    hospital puntual falla."""
    from app.core.database import AsyncSessionLocal
    from app.core.tenant_db import get_tenant_sessionmaker
    from app.tenants.hospitales.models import Tenant

    async with AsyncSessionLocal() as central:
        tenants = (await central.scalars(select(Tenant).where(Tenant.database_name.is_not(None)))).all()

    borrados, fallidos = {}, []
    for tenant in tenants:
        try:
            TenantSession = get_tenant_sessionmaker(tenant.database_name)
            async with TenantSession() as tdb:
                borrados[tenant.database_name] = await purgar_notificaciones_antiguas(tdb, retencion)
        except Exception:
            logger.exception("No se pudo purgar notificaciones SIGARH de %s (%s)", tenant.name, tenant.database_name)
            fallidos.append(tenant.database_name)
    return {"borrados": borrados, "fallidos": fallidos}
