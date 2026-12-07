# backend/app/sigarh/notificaciones/router.py
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_sigarh_user
from app.sigarh.notificaciones.schemas import NotificacionSigarhResponse
from app.sigarh.notificaciones.service import (
    listar_notificaciones, contar_no_leidas, marcar_leida, marcar_todas_leidas,
)

router = APIRouter()


def _usuario_id(current_user: dict) -> uuid.UUID:
    return uuid.UUID(str(current_user.get("sub")))


@router.get("/notificaciones", summary="Listar notificaciones SIGARH")
async def listar(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_sigarh_user),
):
    items, total = await listar_notificaciones(
        db, _usuario_id(current_user), limit, offset,
        active_modules=current_user.get("active_modules"),
    )
    return {"items": [NotificacionSigarhResponse.model_validate(i) for i in items], "total": total}


@router.get("/notificaciones/no-leidas", summary="Cantidad de notificaciones sin leer")
async def no_leidas(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_sigarh_user),
):
    return {"count": await contar_no_leidas(db, _usuario_id(current_user), active_modules=current_user.get("active_modules"))}


@router.patch("/notificaciones/{notif_id}/leer", summary="Marcar una notificación como leída")
async def leer(
    notif_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_sigarh_user),
):
    ok = await marcar_leida(db, notif_id, _usuario_id(current_user))
    if not ok:
        raise HTTPException(404, "Notificación no encontrada")
    return {"ok": True}


@router.patch("/notificaciones/leer-todas", summary="Marcar todas como leídas")
async def leer_todas(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_sigarh_user),
):
    await marcar_todas_leidas(db, _usuario_id(current_user))
    return {"ok": True}
