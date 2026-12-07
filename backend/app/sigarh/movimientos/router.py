import uuid
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.tenants.entitlements import require_module_jwt
from app.sigarh.movimientos.schemas import (
    CambioTurnoCreate, CambioTurnoResponse,
    PapeletaCreate, PapeletaUpdate, PapeletaResponse,
    JustificacionCreate, JustificacionUpdate, JustificacionResponse, JustificacionDecision,
)
from app.sigarh.movimientos import service as svc
from app.sigarh.movimientos.service import (
    listar_licencias_unif, crear_licencia_unif, resumen_licencias_unif, listar_just_vac, crear_just_vac, resumen_just_vac,
)
from app.sigarh.rrhh import service as rrhh_svc

router = APIRouter()


def _any_mod(*codes: str):
    """Como require_any_module_jwt, pero sin restringir al panel 'app': aquí se
    usa para catálogos compartidos por varias pantallas de Movimientos (SIGARH)."""
    checks = [require_module_jwt(c) for c in codes]

    async def dependency(request: Request, current_user: dict = Depends(get_current_user)):
        for check in checks:
            try:
                return await check(request=request, current_user=current_user)
            except HTTPException as exc:
                if exc.status_code != 403:
                    raise
        raise HTTPException(403, detail="Ninguno de los módulos requeridos está activo")

    return dependency


# Un rol con el código completo "sigarh_movimientos" sigue teniendo acceso a
# todo (ver permiso_incluye en app/tenants/modulos/submodulos.py); un rol más
# fino puede limitarse a un solo trámite (ej. solo "Tramitar Papeleta").
_MOD_VACACIONES = require_module_jwt("sigarh_movimientos.vacaciones")
_MOD_LIC_TRAMITAR = require_module_jwt("sigarh_movimientos.licencias_tramitar")
_MOD_LIC_ESTADO = require_module_jwt("sigarh_movimientos.licencias_estado")
_MOD_CT_TRAMITAR = require_module_jwt("sigarh_movimientos.cambio_turno_tramitar")
_MOD_CT_ESTADO = require_module_jwt("sigarh_movimientos.cambio_turno_estado")
_MOD_PAP_TRAMITAR = require_module_jwt("sigarh_movimientos.papeletas_tramitar")
_MOD_PAP_ESTADO = require_module_jwt("sigarh_movimientos.papeletas_estado")
# Catálogos auxiliares (buscar empleado, motivos, servicios): los usan todas
# las pantallas de trámite, así que basta con tener acceso a alguna de ellas.
_MOD_CATALOGOS = _any_mod(
    "sigarh_movimientos.vacaciones",
    "sigarh_movimientos.licencias_tramitar", "sigarh_movimientos.licencias_estado",
    "sigarh_movimientos.cambio_turno_tramitar", "sigarh_movimientos.cambio_turno_estado",
    "sigarh_movimientos.papeletas_tramitar", "sigarh_movimientos.papeletas_estado",
)


def get_tenant_id(current_user: dict, request: Request) -> uuid.UUID:
    tid = current_user.get("tenant_id")
    if not tid:
        tid = request.headers.get("X-Tenant-ID")
    if not tid:
        raise HTTPException(403, detail="Sin tenant asignado")
    return uuid.UUID(tid)


def _nombre(cu: dict) -> str | None:
    return cu.get("name") or cu.get("email")


# ─── Catálogos auxiliares (para los formularios de trámite) ───────────────────

@router.get("/empleados", summary="Empleados para buscar en los formularios")
async def mov_empleados(request: Request, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATALOGOS), current_user: dict = Depends(get_current_user)):
    emps = await rrhh_svc.listar_empleados(db, get_tenant_id(current_user, request))
    return [{"id": e.id, "dni": e.dni, "nombre_completo": e.nombre_completo,
             "cargo_laboral": e.cargo_laboral, "modalidad": e.modalidad, "is_active": e.is_active} for e in emps]


@router.get("/empleados/buscar-dni/{dni}", summary="Buscar un empleado por DNI")
async def mov_buscar_dni(request: Request, dni: str, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATALOGOS), current_user: dict = Depends(get_current_user)):
    e = await rrhh_svc.obtener_empleado_por_dni(db, dni, get_tenant_id(current_user, request))
    if not e:
        raise HTTPException(404, detail=f"No se encontró un empleado con DNI {dni}")
    return {"id": e.id, "dni": e.dni, "nombre_completo": e.nombre_completo,
            "cargo_laboral": e.cargo_laboral, "modalidad": e.modalidad, "is_active": e.is_active}


@router.get("/motivos", summary="Motivos de justificación activos")
async def mov_motivos(request: Request, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATALOGOS), current_user: dict = Depends(get_current_user)):
    return [m for m in await rrhh_svc.listar_motivos(db, get_tenant_id(current_user, request)) if m.get("is_active", True)]


@router.get("/servicios", summary="Servicios (para cambio de turno)")
async def mov_servicios(request: Request, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATALOGOS), current_user: dict = Depends(get_current_user)):
    from app.sigarh.mantenimiento.service import listar_servicios
    items = await listar_servicios(db, get_tenant_id(current_user, request))
    return [{"id": s.id, "nombre": s.nombre} for s in items if getattr(s, "is_active", True)]


# ─── Justificación y Vacaciones (bandeja) ─────────────────────────────────────

@router.get("/vacaciones")
async def listar_vac(
    request: Request, estado: str | None = None, motivo_id: uuid.UUID | None = None,
    limit: int = 300, offset: int = 0,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_VACACIONES), current_user: dict = Depends(get_current_user),
):
    items, total = await listar_just_vac(db, get_tenant_id(current_user, request), estado, motivo_id, limit, offset)
    return {"items": [JustificacionResponse.model_validate(i) for i in items], "total": total}


@router.post("/vacaciones", response_model=JustificacionResponse, status_code=201)
async def crear_vac(
    request: Request, data: JustificacionCreate,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_VACACIONES), current_user: dict = Depends(get_current_user),
):
    try:
        return await crear_just_vac(db, get_tenant_id(current_user, request), data, _nombre(current_user))
    except rrhh_svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))


@router.get("/vacaciones/resumen")
async def resumen_vac(
    request: Request, motivo_id: uuid.UUID | None = None,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_VACACIONES), current_user: dict = Depends(get_current_user),
):
    return await resumen_just_vac(db, get_tenant_id(current_user, request), motivo_id)


_TIPOS_VAC = ["justificacion", "vacacion"]


@router.get("/vacaciones/{id}", response_model=JustificacionResponse)
async def obtener_vac(
    request: Request, id: uuid.UUID,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_VACACIONES), current_user: dict = Depends(get_current_user),
):
    tid = get_tenant_id(current_user, request)
    j = await rrhh_svc._just_orm(db, id, tid, tipos_permitidos=_TIPOS_VAC)
    if not j:
        raise HTTPException(404, detail="No encontrado")
    return (await rrhh_svc._serializar_justificaciones(db, tid, [j]))[0]


@router.patch("/vacaciones/{id}", response_model=JustificacionResponse)
async def actualizar_vac(
    request: Request, id: uuid.UUID, data: JustificacionUpdate,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_VACACIONES), current_user: dict = Depends(get_current_user),
):
    try:
        item = await rrhh_svc.actualizar_justificacion(db, id, get_tenant_id(current_user, request), data, tipos_permitidos=_TIPOS_VAC)
    except rrhh_svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))
    if not item:
        raise HTTPException(404, detail="No encontrado")
    return item


@router.post("/vacaciones/{id}/aprobar", response_model=JustificacionResponse)
async def aprobar_vac(request: Request, id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_VACACIONES), current_user: dict = Depends(get_current_user)):
    return await _decidir(db, id, get_tenant_id(current_user, request), True, _nombre(current_user), tipos_permitidos=_TIPOS_VAC)


@router.post("/vacaciones/{id}/rechazar", response_model=JustificacionResponse)
async def rechazar_vac(request: Request, id: uuid.UUID, data: JustificacionDecision, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_VACACIONES), current_user: dict = Depends(get_current_user)):
    return await _decidir(db, id, get_tenant_id(current_user, request), False, _nombre(current_user), data.motivo_rechazo, tipos_permitidos=_TIPOS_VAC)


# ─── Tramitar / Estado Licencia (tipo="licencia") ────────────────────────────

@router.get("/licencias")
async def listar_lic(
    request: Request, estado: str | None = None, limit: int = 300, offset: int = 0,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_LIC_ESTADO), current_user: dict = Depends(get_current_user),
):
    items, total = await listar_licencias_unif(db, get_tenant_id(current_user, request), estado, limit, offset)
    return {"items": [JustificacionResponse.model_validate(i) for i in items], "total": total}


@router.post("/licencias", response_model=JustificacionResponse, status_code=201)
async def crear_lic(
    request: Request, data: JustificacionCreate,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_LIC_TRAMITAR), current_user: dict = Depends(get_current_user),
):
    try:
        return await crear_licencia_unif(db, get_tenant_id(current_user, request), data, _nombre(current_user))
    except rrhh_svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))


@router.get("/licencias/resumen")
async def resumen_lic(
    request: Request,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_LIC_ESTADO), current_user: dict = Depends(get_current_user),
):
    return await resumen_licencias_unif(db, get_tenant_id(current_user, request))


_TIPOS_LIC = ["licencia"]


@router.get("/licencias/{id}", response_model=JustificacionResponse)
async def obtener_lic(
    request: Request, id: uuid.UUID,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_LIC_ESTADO), current_user: dict = Depends(get_current_user),
):
    tid = get_tenant_id(current_user, request)
    j = await rrhh_svc._just_orm(db, id, tid, tipos_permitidos=_TIPOS_LIC)
    if not j:
        raise HTTPException(404, detail="No encontrado")
    return (await rrhh_svc._serializar_justificaciones(db, tid, [j]))[0]


@router.patch("/licencias/{id}", response_model=JustificacionResponse)
async def actualizar_lic(
    request: Request, id: uuid.UUID, data: JustificacionUpdate,
    db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_LIC_ESTADO), current_user: dict = Depends(get_current_user),
):
    try:
        item = await rrhh_svc.actualizar_justificacion(db, id, get_tenant_id(current_user, request), data, tipos_permitidos=_TIPOS_LIC)
    except rrhh_svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))
    if not item:
        raise HTTPException(404, detail="No encontrado")
    return item


@router.post("/licencias/{id}/aprobar", response_model=JustificacionResponse)
async def aprobar_lic(request: Request, id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_LIC_ESTADO), current_user: dict = Depends(get_current_user)):
    return await _decidir(db, id, get_tenant_id(current_user, request), True, _nombre(current_user), tipos_permitidos=_TIPOS_LIC)


@router.post("/licencias/{id}/rechazar", response_model=JustificacionResponse)
async def rechazar_lic(request: Request, id: uuid.UUID, data: JustificacionDecision, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_LIC_ESTADO), current_user: dict = Depends(get_current_user)):
    return await _decidir(db, id, get_tenant_id(current_user, request), False, _nombre(current_user), data.motivo_rechazo, tipos_permitidos=_TIPOS_LIC)


async def _decidir(db, id, tid, aprobar, revisor, motivo_rechazo=None, tipos_permitidos=None):
    try:
        j = await rrhh_svc.decidir_justificacion(db, id, tid, aprobar, revisor, motivo_rechazo, tipos_permitidos=tipos_permitidos)
    except rrhh_svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))
    if not j:
        raise HTTPException(404, detail="No encontrado")
    return j


async def _ct_decidir(db, id, tid, aprobar, revisor, motivo_rechazo=None):
    try:
        c = await svc.decidir_cambio_turno(db, id, tid, aprobar, revisor, motivo_rechazo)
    except svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))
    if not c:
        raise HTTPException(404, detail="No encontrado")
    return c


async def _pap_decidir(db, id, tid, aprobar, revisor, motivo_rechazo=None):
    try:
        p = await svc.decidir_papeleta(db, id, tid, aprobar, revisor, motivo_rechazo)
    except svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))
    if not p:
        raise HTTPException(404, detail="No encontrado")
    return p


# ─── Cambio de Turno ──────────────────────────────────────────────────────────

@router.get("/cambio-turno")
async def listar_ct(request: Request, estado: str | None = None, limit: int = 300, offset: int = 0, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CT_ESTADO), current_user: dict = Depends(get_current_user)):
    items, total = await svc.listar_cambios_turno(db, get_tenant_id(current_user, request), estado, limit, offset)
    return {"items": [CambioTurnoResponse.model_validate(i) for i in items], "total": total}


@router.get("/cambio-turno/resumen")
async def resumen_ct(request: Request, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CT_ESTADO), current_user: dict = Depends(get_current_user)):
    return await svc.resumen_cambios_turno(db, get_tenant_id(current_user, request))


@router.post("/cambio-turno", response_model=CambioTurnoResponse, status_code=201)
async def crear_ct(request: Request, data: CambioTurnoCreate, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CT_TRAMITAR), current_user: dict = Depends(get_current_user)):
    try:
        return await svc.crear_cambio_turno(db, get_tenant_id(current_user, request), data, _nombre(current_user))
    except svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))


@router.post("/cambio-turno/{id}/aprobar", response_model=CambioTurnoResponse)
async def aprobar_ct(request: Request, id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CT_ESTADO), current_user: dict = Depends(get_current_user)):
    return await _ct_decidir(db, id, get_tenant_id(current_user, request), True, _nombre(current_user))


@router.post("/cambio-turno/{id}/rechazar", response_model=CambioTurnoResponse)
async def rechazar_ct(request: Request, id: uuid.UUID, data: JustificacionDecision, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CT_ESTADO), current_user: dict = Depends(get_current_user)):
    return await _ct_decidir(db, id, get_tenant_id(current_user, request), False, _nombre(current_user), data.motivo_rechazo)


# ─── Papeletas ────────────────────────────────────────────────────────────────

@router.get("/papeletas")
async def listar_pap(request: Request, estado: str | None = None, fecha: date | None = None, limit: int = 300, offset: int = 0, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_PAP_ESTADO), current_user: dict = Depends(get_current_user)):
    items, total = await svc.listar_papeletas(db, get_tenant_id(current_user, request), estado, fecha, limit, offset)
    return {"items": [PapeletaResponse.model_validate(i) for i in items], "total": total}


@router.get("/papeletas/resumen")
async def resumen_pap(request: Request, fecha: date | None = None, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_PAP_ESTADO), current_user: dict = Depends(get_current_user)):
    return await svc.resumen_papeletas(db, get_tenant_id(current_user, request), fecha)


@router.post("/papeletas", response_model=PapeletaResponse, status_code=201)
async def crear_pap(request: Request, data: PapeletaCreate, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_PAP_TRAMITAR), current_user: dict = Depends(get_current_user)):
    try:
        return await svc.crear_papeleta(db, get_tenant_id(current_user, request), data, _nombre(current_user))
    except svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))


@router.patch("/papeletas/{id}", response_model=PapeletaResponse)
async def actualizar_pap(request: Request, id: uuid.UUID, data: PapeletaUpdate, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_PAP_ESTADO), current_user: dict = Depends(get_current_user)):
    try:
        item = await svc.actualizar_papeleta(db, id, get_tenant_id(current_user, request), data)
    except svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))
    if not item:
        raise HTTPException(404, detail="No encontrado")
    return item


@router.post("/papeletas/{id}/aprobar", response_model=PapeletaResponse)
async def aprobar_pap(request: Request, id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_PAP_ESTADO), current_user: dict = Depends(get_current_user)):
    return await _pap_decidir(db, id, get_tenant_id(current_user, request), True, _nombre(current_user))


@router.post("/papeletas/{id}/rechazar", response_model=PapeletaResponse)
async def rechazar_pap(request: Request, id: uuid.UUID, data: JustificacionDecision, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_PAP_ESTADO), current_user: dict = Depends(get_current_user)):
    return await _pap_decidir(db, id, get_tenant_id(current_user, request), False, _nombre(current_user), data.motivo_rechazo)


@router.post("/papeletas/{id}/registrar-retorno", response_model=PapeletaResponse)
async def retorno_pap(request: Request, id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_PAP_ESTADO), current_user: dict = Depends(get_current_user)):
    try:
        p = await svc.registrar_retorno_papeleta(db, id, get_tenant_id(current_user, request))
    except svc.ReglaNegocioError as e:
        raise HTTPException(409, detail=str(e))
    if not p:
        raise HTTPException(404, detail="No encontrado")
    return p