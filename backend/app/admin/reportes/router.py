# backend/app/admin/reportes/router.py
import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_admin_user
from app.admin.reportes.schemas import HospitalModuleReportItem, MonthlyReportResponse
from app.admin.reportes.service import get_hospitals_modules_report, get_monthly_report

router = APIRouter()


@router.get("/reportes/capacidades")
async def capacidades(current_user: dict = Depends(get_admin_user)):
    from app.core.config import settings
    return {"monthly_async": settings.ASYNC_MONTHLY_REPORTS}


@router.post("/reportes/mensuales/trabajos", status_code=202)
async def solicitar_reporte(
    month: str,
    tenant_id: uuid.UUID | None = None,
    current_user: dict = Depends(get_admin_user),
):
    from app.core.config import settings
    from app.admin.reportes.jobs import submit_report
    if not settings.ASYNC_MONTHLY_REPORTS:
        raise HTTPException(503, "Generacion asincrona no habilitada")
    try:
        return await submit_report(str(current_user["sub"]), month, tenant_id)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


@router.get("/reportes/mensuales/trabajos/{job_id}")
async def consultar_reporte(job_id: uuid.UUID, current_user: dict = Depends(get_admin_user)):
    from app.admin.reportes.jobs import report_status
    return await report_status(str(current_user["sub"]), job_id)


@router.get("/reportes/hospitales-modulos", response_model=list[HospitalModuleReportItem], summary="Reporte hospitales y módulos")
async def reporte_hospitales_modulos(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_admin_user),
):
    return await get_hospitals_modules_report(db)


@router.get("/reportes/mensuales", response_model=MonthlyReportResponse, summary="Reporte mensual del sistema")
async def reporte_mensual(
    month: str,
    tenant_id: uuid.UUID | None = None,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_admin_user),
):
    try:
        return await get_monthly_report(db, month, tenant_id)
    except ValueError as exc:
        raise HTTPException(422, detail=str(exc)) from exc
