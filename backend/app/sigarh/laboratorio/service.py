import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_
from app.sigarh.laboratorio.models import ExamenLaboratorio


async def listar(
    db: AsyncSession, tenant_id: uuid.UUID, categoria: str | None = None,
    busqueda: str | None = None, limit: int = 300, offset: int = 0,
) -> tuple[list[ExamenLaboratorio], int]:
    limit = max(1, min(limit, 1000))
    query = select(ExamenLaboratorio).where(ExamenLaboratorio.tenant_id == tenant_id)
    if categoria:
        query = query.where(ExamenLaboratorio.categoria == categoria)
    if busqueda:
        patron = f"%{busqueda.strip()}%"
        query = query.where(or_(ExamenLaboratorio.nombre.ilike(patron), ExamenLaboratorio.codigo.ilike(patron)))
    total = await db.scalar(select(func.count()).select_from(query.subquery())) or 0
    query = query.order_by(ExamenLaboratorio.nombre).offset(offset).limit(limit)
    result = await db.execute(query)
    return result.scalars().all(), total


async def listar_categorias(db: AsyncSession, tenant_id: uuid.UUID) -> list[str]:
    """Categorias distintas de TODO el catalogo del tenant, no solo de la
    pagina cargada -- antes el dropdown de filtro en el frontend se
    calculaba con `lista.map(e => e.categoria)` sobre lo ya paginado, asi
    que una categoria que solo existiera en examenes fuera de la primera
    pagina jamas aparecia como opcion."""
    result = await db.scalars(
        select(ExamenLaboratorio.categoria)
        .where(ExamenLaboratorio.tenant_id == tenant_id, ExamenLaboratorio.categoria.is_not(None))
        .distinct().order_by(ExamenLaboratorio.categoria)
    )
    return list(result.all())


async def obtener(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> ExamenLaboratorio | None:
    result = await db.execute(
        select(ExamenLaboratorio).where(ExamenLaboratorio.id == id, ExamenLaboratorio.tenant_id == tenant_id)
    )
    return result.scalar_one_or_none()


async def crear(db: AsyncSession, tenant_id: uuid.UUID, data) -> ExamenLaboratorio:
    item = ExamenLaboratorio(tenant_id=tenant_id, **data.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


async def actualizar(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> ExamenLaboratorio | None:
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