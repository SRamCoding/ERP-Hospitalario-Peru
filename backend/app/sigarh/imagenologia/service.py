import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_
from app.sigarh.imagenologia.models import ExamenImagenologia


async def listar(
    db: AsyncSession, tenant_id: uuid.UUID, modalidad: str | None = None,
    busqueda: str | None = None, limit: int = 300, offset: int = 0,
) -> tuple[list[ExamenImagenologia], int]:
    limit = max(1, min(limit, 1000))
    query = select(ExamenImagenologia).where(ExamenImagenologia.tenant_id == tenant_id)
    if modalidad:
        query = query.where(ExamenImagenologia.modalidad == modalidad)
    if busqueda:
        patron = f"%{busqueda.strip()}%"
        query = query.where(or_(ExamenImagenologia.nombre.ilike(patron), ExamenImagenologia.codigo.ilike(patron)))
    total = await db.scalar(select(func.count()).select_from(query.subquery())) or 0
    query = query.order_by(ExamenImagenologia.modalidad, ExamenImagenologia.nombre).offset(offset).limit(limit)
    result = await db.execute(query)
    return result.scalars().all(), total


async def listar_modalidades(db: AsyncSession, tenant_id: uuid.UUID) -> list[str]:
    """Modalidades distintas de TODO el catalogo del tenant, no solo de la
    pagina cargada -- mismo motivo que listar_categorias() en
    laboratorio/service.py."""
    result = await db.scalars(
        select(ExamenImagenologia.modalidad)
        .where(ExamenImagenologia.tenant_id == tenant_id, ExamenImagenologia.modalidad.is_not(None))
        .distinct().order_by(ExamenImagenologia.modalidad)
    )
    return list(result.all())


async def obtener(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> ExamenImagenologia | None:
    result = await db.execute(
        select(ExamenImagenologia).where(ExamenImagenologia.id == id, ExamenImagenologia.tenant_id == tenant_id)
    )
    return result.scalar_one_or_none()


async def crear(db: AsyncSession, tenant_id: uuid.UUID, data) -> ExamenImagenologia:
    item = ExamenImagenologia(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


async def actualizar(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> ExamenImagenologia | None:
    item = await obtener(db, id, tenant_id)
    if not item:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.commit()
    await db.refresh(item)
    return item


async def eliminar(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    item = await obtener(db, id, tenant_id)
    if not item:
        return False
    await db.delete(item)
    await db.commit()
    return True