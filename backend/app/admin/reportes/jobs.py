"""Application service for owner-scoped, short-lived monthly report jobs."""

import asyncio
import logging
import uuid

from fastapi import HTTPException

from app.admin.reportes.periods import monthly_bounds
from app.admin.reportes.schemas import MonthlyReportResponse
from app.core.redis import redis_client

logger = logging.getLogger(__name__)
OWNER_TTL = 3600


async def submit_report(owner: str, month: str, tenant_id: uuid.UUID | None) -> dict:
    monthly_bounds(month)
    from workers.tasks import generar_reporte_mensual

    job_id = str(uuid.uuid4())
    owner_key = f"monthly_report:owner:{job_id}"
    # One admission per account per 10s; no global lock between hospitals.
    try:
        admitted = await redis_client.set(
            f"monthly_report:limit:{owner}", "1", nx=True, ex=10
        )
        if not admitted:
            raise HTTPException(
                429, "Espere unos segundos antes de generar otro reporte"
            )
        await redis_client.set(owner_key, owner, ex=OWNER_TTL)
        await asyncio.to_thread(
            generar_reporte_mensual.apply_async,
            kwargs={"month": month, "tenant_id": str(tenant_id) if tenant_id else None},
            task_id=job_id,
            expires=300,
            retry=False,
            queue="reports",
        )
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("No se pudo encolar el reporte mensual")
        # Do not claim success if the broker or Redis is unavailable.
        raise HTTPException(
            503, "No se pudo encolar el reporte; intente nuevamente"
        ) from exc
    return {"id": job_id, "status": "PENDING"}


async def report_status(owner: str, job_id: uuid.UUID) -> dict:
    from workers.celery_app import celery_app

    try:
        stored_owner = await redis_client.get(f"monthly_report:owner:{job_id}")
        if stored_owner != owner:
            raise HTTPException(404, "Reporte inexistente o vencido")

        def read_result():
            result = celery_app.AsyncResult(str(job_id))
            state = result.state
            # Never expose exception text, traceback, or arbitrary task results.
            if state == "SUCCESS":
                data = MonthlyReportResponse.model_validate(result.result)
                return {
                    "id": str(job_id),
                    "status": state,
                    "report": data.model_dump(mode="json"),
                }
            if state in {"FAILURE", "REVOKED"}:
                return {
                    "id": str(job_id),
                    "status": "FAILURE",
                    "message": "No se pudo generar el reporte",
                }
            return {"id": str(job_id), "status": "PENDING"}

        return await asyncio.to_thread(read_result)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("No se pudo consultar el reporte mensual")
        raise HTTPException(503, "No se pudo consultar el reporte") from exc
