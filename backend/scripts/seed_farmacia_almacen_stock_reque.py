"""Crea el Almacen de Farmacia y stock inicial en Hospital Reque, usando los
servicios reales (crear_almacen / create_movement), para que el flujo
Receta -> Farmacia -> Dispensar por FEFO funcione de punta a punta en la
demo. Un solo uso: si el almacen ya existe no se duplica.
"""
import asyncio
import uuid
from datetime import date, timedelta
from decimal import Decimal

import main  # noqa: F401
from sqlalchemy import select

from app.core.tenant_db import get_tenant_sessionmaker, _tenant_engines
from app.sigarh.config_farmacia.models import Almacen, Medicamento
from app.sigarh.config_farmacia.schemas import AlmacenCreate
from app.sigarh.config_farmacia.service import crear_almacen
from app.hospital.farmacia.schemas import MovimientoIn, MovimientoItemIn
from app.hospital.farmacia.service import create_movement

TENANT_ID = uuid.UUID("55540838-24a6-4e78-843b-f9b93e57733a")
DB_NAME = "his_hospital_reque"
CODIGO_ALMACEN = "FAR-01"


async def main_():
    Session = get_tenant_sessionmaker(DB_NAME)
    async with Session() as db:
        almacen = await db.scalar(select(Almacen).where(Almacen.tenant_id == TENANT_ID, Almacen.codigo == CODIGO_ALMACEN))
        if not almacen:
            almacen = await crear_almacen(db, TENANT_ID, AlmacenCreate(
                codigo=CODIGO_ALMACEN, nombre="Farmacia Central Reque", tipo="farmacia",
                fuente_financiamiento="sismed", ubicacion_fisica="Primer piso, ala de Consulta Externa",
                despacha_recetas=True, is_active=True,
            ))
            print("Almacen creado:", almacen.id, almacen.nombre)
        else:
            print("Almacen ya existia:", almacen.id, almacen.nombre)

        medicamentos = (await db.execute(
            select(Medicamento).where(Medicamento.tenant_id == TENANT_ID, Medicamento.is_active == True)
        )).scalars().all()
        if not medicamentos:
            print("No hay medicamentos activos en el catalogo; nada que ingresar.")
            return

        vence = date.today() + timedelta(days=540)
        items = [
            MovimientoItemIn(
                medicamento_id=m.id, numero_lote=f"LOTE-{m.codigo_interno}-2026", fecha_vencimiento=vence,
                cantidad=Decimal("200"), precio_unitario=Decimal("0.50"),
            )
            for m in medicamentos
        ]
        user = {"name": "Carga inicial de stock (preparación demo)", "sub": str(uuid.uuid4())}
        movimiento = await create_movement(db, TENANT_ID, user, MovimientoIn(
            tipo="INGRESO", ambito="FARMACIA", concepto="Ingreso inicial de stock para demo",
            almacen_destino_id=almacen.id, confirmar=True,
            observaciones="Carga inicial de stock para presentacion; cantidades de demo, no reales.",
            items=items,
        ))
        print("Movimiento de ingreso confirmado:", movimiento["numero"] if isinstance(movimiento, dict) else movimiento)
        for m in medicamentos:
            print(f" - {m.codigo_interno} {m.nombre_comercial}: 200 unidades, lote LOTE-{m.codigo_interno}-2026, vence {vence}")

    for motor in _tenant_engines.values():
        await motor.dispose()


asyncio.run(main_())
