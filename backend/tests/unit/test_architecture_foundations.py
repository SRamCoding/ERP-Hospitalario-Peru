import uuid
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi import HTTPException
from pydantic import ValidationError

from app.admin.reportes import jobs
from app.admin.reportes.periods import monthly_bounds
from app.core.config import Settings
from app.core.tenant_db import (
    create_tenant_database,
    get_tenant_engine,
    run_tenant_migrations,
)
from app.core.tenant_identifiers import validate_tenant_database_name


@pytest.mark.parametrize(
    "name",
    [
        "postgres",
        "erp_central",
        'his_x";DROP DATABASE x;--',
        "his_x?host=other",
        "his_",
        "his_" + "x" * 60,
        "his_x/y",
    ],
)
async def test_invalid_database_rejected_before_any_engine(name):
    with patch("app.core.tenant_db.create_async_engine") as engine:
        with pytest.raises(ValueError):
            await create_tenant_database(name)
        with pytest.raises(ValueError):
            get_tenant_engine(name)
        with pytest.raises(ValueError):
            run_tenant_migrations(name)
        engine.assert_not_called()


def test_valid_tenant_identifier():
    assert validate_tenant_database_name("his_hospital_reque") == "his_hospital_reque"


@pytest.mark.parametrize(
    "field,value",
    [("DB_POOL_SIZE", 0), ("TENANT_DB_MAX_OVERFLOW", -1), ("DB_POOL_TIMEOUT", 0)],
)
def test_pool_configuration_rejects_unbounded_or_invalid_values(field, value):
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            DATABASE_URL="postgresql://test",
            REDIS_URL="redis://test",
            RABBITMQ_URL="memory://",
            SECRET_KEY="test",
            **{field: value},
        )


@pytest.mark.parametrize(
    "month", ["2026-1", "2026-13", "0000-01", "9999-12", "2026-01-extra"]
)
def test_invalid_month_rejected(month):
    with pytest.raises(ValueError):
        monthly_bounds(month)


def test_calendar_rollover_and_lima_boundary():
    start, end = monthly_bounds("2026-12")
    assert start.isoformat() == "2026-12-01T05:00:00"
    assert end.isoformat() == "2027-01-01T05:00:00"


async def test_job_is_owned_and_duplicate_submissions_limited():
    owner = str(uuid.uuid4())
    with patch("workers.tasks.generar_reporte_mensual.apply_async") as enqueue:
        result = await jobs.submit_report(owner, "2026-09", None)
        assert (
            await jobs.redis_client.get(f"monthly_report:owner:{result['id']}") == owner
        )
        enqueue.assert_called_once()
        with pytest.raises(HTTPException) as error:
            await jobs.submit_report(owner, "2026-09", None)
        assert error.value.status_code == 429


async def test_foreign_job_never_reads_celery_result():
    job_id = uuid.uuid4()
    await jobs.redis_client.set(f"monthly_report:owner:{job_id}", "owner")
    with patch("workers.celery_app.celery_app.AsyncResult") as result:
        with pytest.raises(HTTPException) as error:
            await jobs.report_status("other", job_id)
        assert error.value.status_code == 404
        result.assert_not_called()


async def test_failed_job_does_not_expose_internal_exception():
    job_id = uuid.uuid4()
    await jobs.redis_client.set(f"monthly_report:owner:{job_id}", "owner")
    with patch(
        "workers.celery_app.celery_app.AsyncResult",
        return_value=SimpleNamespace(state="FAILURE", result="secret password"),
    ):
        result = await jobs.report_status("owner", job_id)
    assert result["status"] == "FAILURE"
    assert "secret" not in str(result)


async def test_enqueue_failure_is_not_reported_as_accepted():
    with (
        patch(
            "workers.tasks.generar_reporte_mensual.apply_async",
            side_effect=RuntimeError("broker down"),
        ),
        pytest.raises(HTTPException) as error,
    ):
        await jobs.submit_report(str(uuid.uuid4()), "2026-09", None)
    assert error.value.status_code == 503


async def test_invalid_month_does_not_enqueue():
    with patch("workers.tasks.generar_reporte_mensual.apply_async") as enqueue:
        with pytest.raises(ValueError):
            await jobs.submit_report("owner", "9999-12", None)
        enqueue.assert_not_called()


async def test_monthly_stats_use_one_query_per_hospital():
    from app.admin.reportes.service import _stats_hospital

    db = AsyncMock()
    result = MagicMock()
    result.one.return_value = SimpleNamespace(pacientes=4, usuarios=7)
    db.execute.return_value = result
    context = AsyncMock()
    context.__aenter__.return_value = db
    hospital = SimpleNamespace(database_name="his_test", name="Test")
    with patch(
        "app.admin.reportes.service.get_tenant_sessionmaker",
        return_value=lambda: context,
    ):
        assert await _stats_hospital(hospital, *monthly_bounds("2026-09")) == (
            4,
            7,
            True,
        )
    db.execute.assert_awaited_once()
    db.scalar.assert_not_awaited()


def test_report_routes_reject_non_admin():
    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    from app.admin.reportes.router import router
    from app.core.dependencies import get_current_user

    app = FastAPI()
    app.include_router(router)
    app.dependency_overrides[get_current_user] = lambda: {
        "panel": "sigarh",
        "role": "administrador",
        "sub": str(uuid.uuid4()),
    }
    with TestClient(app) as client:
        assert client.get("/reportes/capacidades").status_code == 403
        assert (
            client.post("/reportes/mensuales/trabajos?month=2026-09").status_code == 403
        )
        assert (
            client.get(f"/reportes/mensuales/trabajos/{uuid.uuid4()}").status_code
            == 403
        )


async def test_success_result_matches_schema():
    job_id = uuid.uuid4()
    await jobs.redis_client.set(f"monthly_report:owner:{job_id}", "owner")
    report = {
        "month": "2026-09",
        "total_hospitales_activos": 0,
        "pacientes_nuevos_total": 0,
        "modules_coverage": [],
        "hospitales": [],
        "hospitales_registrados_periodo": [],
        "usuarios_centrales_registrados": 0,
    }
    with patch(
        "workers.celery_app.celery_app.AsyncResult",
        return_value=SimpleNamespace(state="SUCCESS", result=report),
    ):
        result = await jobs.report_status("owner", job_id)
    assert result["report"]["month"] == "2026-09"
    assert result["status"] == "SUCCESS"
