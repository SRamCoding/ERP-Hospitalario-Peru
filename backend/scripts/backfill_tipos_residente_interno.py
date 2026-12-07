"""Backfill: agrega los TipoTrabajador 'Residente' e 'Interno' (con su
categoria_personal) a los hospitales reales que ya estaban provisionados
antes de este cambio. Idempotente via asegurar_escalas() (evita duplicados
por codigo). Correr una vez por hospital real tras desplegar el cambio en
escalas_catalogo.py; los hospitales nuevos ya lo reciben automaticamente en
app/tenants/hospitales/service.py.
"""
import asyncio
import main  # noqa: F401
from sqlalchemy import select
from app.core.tenant_db import get_tenant_sessionmaker, _tenant_engines
from app.core.database import AsyncSessionLocal
from app.tenants.hospitales.models import Tenant
from app.sigarh.mantenimiento.escalas_catalogo import asegurar_escalas


async def main_():
    async with AsyncSessionLocal() as central:
        tenants = (await central.execute(
            select(Tenant).where(Tenant.is_active.is_(True), Tenant.database_name.isnot(None))
        )).scalars().all()

    for t in tenants:
        if not t.database_name:
            continue
        Session = get_tenant_sessionmaker(t.database_name)
        async with Session() as db:
            await asegurar_escalas(db, t.id)
            await db.commit()
        print(f"OK: {t.database_name} (tenant_id={t.id})")

    for motor in _tenant_engines.values():
        await motor.dispose()


asyncio.run(main_())
