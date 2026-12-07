from fastapi import Request
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from app.core.config import settings


# Motor principal — BD central (tenants, módulos, usuarios globales)
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,       # muestra las queries en consola en desarrollo
    pool_size=settings.DB_POOL_SIZE,
    max_overflow=settings.DB_MAX_OVERFLOW,
    pool_pre_ping=True,        # verifica conexión antes de usarla
    pool_recycle=1800,         # recicla conexiones antes de que un firewall/LB intermedio las corte por inactividad
    pool_timeout=settings.DB_POOL_TIMEOUT,
)

# Sesión async — equivalente al DB facade de Laravel
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """Base para todos los modelos SQLAlchemy."""
    pass


async def _bd_fisica_sigarh(request: Request) -> str | None:
    """Resuelve el nombre de la BD física del hospital para una petición /sigarh/*.

    El JWT ya trae tenant_id resuelto (usuario_actual/contexto_sigarh); se lee
    ahí directamente para evitar depender de get_current_user (que a su vez
    depende de get_db) y así no crear una dependencia circular. El panel admin
    no tiene tenant_id en su JWT y usa el header X-Tenant-ID como excepción
    (mismo criterio que get_tenant_id() en sigarh/mantenimiento/router.py).
    """
    import uuid as _uuid
    from app.core.security import verify_token

    from fastapi import HTTPException
    from app.core.panel import resolver_token
    token = resolver_token(request)
    payload = verify_token(token) if token else None
    if not payload or payload.get("type") != "access":
        raise HTTPException(401, "Token invalido o expirado")
    is_admin = payload.get("panel") == "admin" and payload.get("role") == "administrador"
    tenant_id_raw = payload.get("tenant_id")
    if is_admin:
        tenant_id_raw = request.headers.get("X-Tenant-ID") or tenant_id_raw
    try:
        tenant_id = _uuid.UUID(str(tenant_id_raw))
    except (ValueError, TypeError):
        raise HTTPException(403, "Seleccione un hospital valido")

    # database_name no cambia nunca para un hospital ya aprovisionado (se
    # asigna una sola vez) -- sin esto, CADA peticion a /sigarh/* o /app/*
    # abria su PROPIA sesion central solo para este SELECT, ademas de la
    # que ya abre get_current_user. TTL corto para que desactivar un
    # hospital surta efecto pronto, igual que get_current_tenant en
    # tenancy.py y require_module_jwt en entitlements.py.
    from app.core.redis import cache_get, cache_set
    cache_key = f"tenant_db_name:{tenant_id}"
    try:
        cached = await cache_get(cache_key)
    except Exception:
        cached = None
    if cached is not None:
        if not cached:
            # sentinel de "hospital inactivo/inexistente" -- debe rechazar
            # igual que el camino sin cache, no caer silenciosamente a la
            # sesion central por defecto de get_db().
            raise HTTPException(403, "Hospital inactivo o inexistente")
        return cached

    from app.tenants.hospitales.models import Tenant
    async with AsyncSessionLocal() as central:
        tenant = await central.get(Tenant, tenant_id)
    if not tenant or not tenant.is_active:
        try:
            await cache_set(cache_key, "", expire=60)
        except Exception:
            pass
        raise HTTPException(403, "Hospital inactivo o inexistente")
    try:
        await cache_set(cache_key, tenant.database_name, expire=60)
    except Exception:
        pass
    return tenant.database_name


async def get_db_central(request: Request) -> AsyncSession:
    """Siempre la BD central. Uso exclusivo de get_current_user (necesita
    resolver Tenant/User centrales antes de saber a qué hospital pertenece
    la petición); nunca la use un router de negocio."""
    from app.core.audit import init_audit_batch, flush_pending_audits

    init_audit_batch()
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        else:
            ip = request.client.host if request.client else None
            await flush_pending_audits(ip)
        finally:
            await session.close()


async def get_db(request: Request) -> AsyncSession:
    """SIGARH y APP comparten la base hospitalaria; admin usa la central."""
    from app.core.audit import init_audit_batch, flush_pending_audits

    session_factory = AsyncSessionLocal
    if request.url.path.startswith(("/sigarh/", "/app/")):
        database_name = await _bd_fisica_sigarh(request)
        if database_name:
            from app.core.tenant_db import get_tenant_sessionmaker
            session_factory = get_tenant_sessionmaker(database_name)

    init_audit_batch()
    async with session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        else:
            ip = request.client.host if request.client else None
            await flush_pending_audits(ip)
        finally:
            await session.close()
