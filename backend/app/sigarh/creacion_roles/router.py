import uuid
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.tenants.entitlements import require_module_jwt
from app.tenants.modulos.submodulos import permiso_incluye
from app.sigarh.creacion_roles.models import MODALIDADES, CATEGORIAS_PERSONAL, Rol, RolEmpleado, RolActividad, RolTurno
from app.sigarh.rrhh.models import Empleado
from app.sigarh.creacion_roles.schemas import (
    RolCreate, RolUpdate, RolListItem, RolDetail,
    PersonalRequest, ActividadesRequest, TurnoRequest,
)
from app.sigarh.creacion_roles import service as svc

router = APIRouter()
_MOD = require_module_jwt("sigarh_creacion_roles")


def _any_mod(*codes: str):
    """Como require_module_jwt, pero autoriza si el usuario tiene CUALQUIERA
    de los codigos dados (modulo padre completo, o cualquier submodulo
    puntual) -- mismo patron ya usado en nutricion/router.py. Antes cada
    endpoint de este archivo exigia el modulo padre completo via _MOD: una
    cuenta con SOLO el permiso fino "sigarh_creacion_roles.medicos" (sin el
    padre) recibia 403 en TODO este router, y el filtrado por categoria que
    anuncia el catalogo de submodulos nunca llegaba a aplicarse -- el 403
    pasaba antes. Esta dependencia solo abre la puerta (hospital con el
    modulo contratado + usuario con AL MENOS una categoria); la categoria
    puntual involucrada en cada operacion se verifica aparte, mas abajo con
    _verificar_categoria()."""
    checks = [require_module_jwt(c) for c in codes]

    async def dependency(request: Request, current_user: dict = Depends(get_current_user)):
        for check in checks:
            try:
                await check(request=request, current_user=current_user)
                return current_user
            except HTTPException as error:
                if error.status_code != 403:
                    raise
        raise HTTPException(403, detail="Su perfil no permite este módulo")

    return dependency


_MOD_CATEGORIAS = _any_mod(
    "sigarh_creacion_roles",
    *(f"sigarh_creacion_roles.{c}" for c in CATEGORIAS_PERSONAL),
)


def _tid(current_user: dict, request: Request) -> uuid.UUID:
    tid = current_user.get("tenant_id") or request.headers.get("X-Tenant-ID")
    if not tid:
        raise HTTPException(403, detail="Sin tenant asignado")
    return uuid.UUID(str(tid))


def _nombre(current_user: dict) -> str | None:
    return current_user.get("name") or current_user.get("email")


def _rn(exc: svc.ReglaNegocioError):
    return HTTPException(409, detail=str(exc))


# ─── Permisos por categoría de personal ──────────────────────────────────────
# El catalogo de submodulos (app/tenants/modulos/submodulos.py) anuncia
# permisos finos como "sigarh_creacion_roles.medicos", pero antes CADA
# endpoint de este router exigia el modulo padre completo via _MOD -- una
# cuenta con el permiso fino (sin el padre) recibia 403 en todo, y el filtro
# por categoria anunciado en el menu nunca se aplicaba de verdad. Estas
# funciones resuelven la categoria real del recurso (Rol o uno de sus
# sub-recursos anidados) y verifican el permiso puntual antes de continuar.

def _categorias_permitidas(current_user: dict) -> list[str] | None:
    """None = acceso al modulo completo (todas las categorias, sin filtrar).
    Si no, la lista de categorias puntuales que el usuario si tiene.

    panel=="admin" es una excepcion deliberada: require_module_jwt() (y por
    lo tanto _MOD_CATEGORIAS, que se construye sobre el) nunca exige
    active_modules para el panel admin -- un administrador ERP autoriza por
    el modulo CONTRATADO del hospital, no por permisos de usuario propios
    (esos no existen para una cuenta admin). Sin este mismo criterio aca, un
    admin sin active_modules explicitos (el caso normal) veia
    categorias_permitidas=[] y quedaba bloqueado en todo este router pese a
    tener acceso general valido -- una regresion nueva introducida al
    agregar el filtro por categoria, no un problema preexistente."""
    if current_user.get("panel") == "admin":
        return None
    activos = current_user.get("active_modules") or []
    if "sigarh_creacion_roles" in activos:
        return None
    return [c for c in CATEGORIAS_PERSONAL if permiso_incluye(activos, f"sigarh_creacion_roles.{c}")]


def _verificar_categoria(current_user: dict, categoria: str | None) -> None:
    if not categoria:
        return
    if current_user.get("panel") == "admin":
        return
    activos = current_user.get("active_modules") or []
    if not permiso_incluye(activos, f"sigarh_creacion_roles.{categoria}"):
        raise HTTPException(403, detail="No tiene permiso para esta categoría de personal.")


async def _categoria_de_rol(db: AsyncSession, tid: uuid.UUID, rol_id: uuid.UUID) -> str | None:
    return await db.scalar(select(Rol.categoria_personal).where(Rol.id == rol_id, Rol.tenant_id == tid))


async def _categoria_de_rol_empleado(db: AsyncSession, tid: uuid.UUID, rol_empleado_id: uuid.UUID) -> str | None:
    return await db.scalar(
        select(Rol.categoria_personal)
        .join(RolEmpleado, RolEmpleado.rol_id == Rol.id)
        .where(RolEmpleado.id == rol_empleado_id, Rol.tenant_id == tid)
    )


async def _categoria_de_rol_actividad(db: AsyncSession, tid: uuid.UUID, rol_actividad_id: uuid.UUID) -> str | None:
    return await db.scalar(
        select(Rol.categoria_personal)
        .join(RolEmpleado, RolEmpleado.rol_id == Rol.id)
        .join(RolActividad, RolActividad.rol_empleado_id == RolEmpleado.id)
        .where(RolActividad.id == rol_actividad_id, Rol.tenant_id == tid)
    )


async def _categoria_de_rol_turno(db: AsyncSession, tid: uuid.UUID, rol_turno_id: uuid.UUID) -> str | None:
    return await db.scalar(
        select(Rol.categoria_personal)
        .join(RolEmpleado, RolEmpleado.rol_id == Rol.id)
        .join(RolActividad, RolActividad.rol_empleado_id == RolEmpleado.id)
        .join(RolTurno, RolTurno.rol_actividad_id == RolActividad.id)
        .where(RolTurno.id == rol_turno_id, Rol.tenant_id == tid)
    )


# ─── Config para el frontend ─────────────────────────────────────────────────

@router.get("/modalidades")
async def modalidades(tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    return MODALIDADES


@router.get("/personal-disponible")
async def personal_disponible(
    request: Request,
    servicio_id: uuid.UUID | None = None,
    rol_id: uuid.UUID | None = None,
    db: AsyncSession = Depends(get_db),
    tenant=Depends(_MOD_CATEGORIAS),
    current_user: dict = Depends(get_current_user),
):
    tid = _tid(current_user, request)
    stmt = select(Empleado).where(Empleado.tenant_id == tid, Empleado.is_active.is_(True))
    if servicio_id:
        stmt = stmt.where(Empleado.servicio_id == servicio_id)
    emps = (await db.execute(stmt.order_by(Empleado.apellido_paterno))).scalars().all()

    if rol_id:
        # Un rol_id que no exista (o sea de otro tenant) devolvia
        # categoria_de_rol=None -- _verificar_categoria() no rechaza None
        # (lo trata como "nada que verificar", ver su propia definicion), y
        # el `if categoria_de_rol:` de abajo tampoco aplicaba NINGUN filtro
        # en ese caso: un rol_id inventado devolvia el personal SIN filtrar
        # por categoria, saltandose la proteccion que si funciona cuando el
        # rol_id es real. Ahora un rol_id que no resuelve a un rol real de
        # este hospital es 404, igual que en el resto de este router.
        categoria_de_rol = await db.scalar(select(Rol.categoria_personal).where(Rol.id == rol_id, Rol.tenant_id == tid))
        if categoria_de_rol is None:
            raise HTTPException(404, detail="Rol no encontrado")
        _verificar_categoria(current_user, categoria_de_rol)
        categorias = await svc.categorias_de_empleados(db, emps)
        emps = [e for e in emps if categorias.get(e.id) == categoria_de_rol]
    else:
        # Sin rol_id, antes se devolvia el directorio COMPLETO del hospital
        # (nombre + DNI de cualquier empleado activo) sin filtrar -- una
        # cuenta con acceso a una sola categoria (ej. solo "medicos") podia
        # ver a todo el personal del hospital con solo omitir rol_id.
        permitidas = _categorias_permitidas(current_user)
        if permitidas is not None:
            categorias = await svc.categorias_de_empleados(db, emps)
            emps = [e for e in emps if categorias.get(e.id) in permitidas]

    return [
        {"id": str(e.id), "nombre_completo": e.nombre_completo, "dni": e.dni, "cargo_laboral": e.cargo_laboral}
        for e in emps
    ]


# ─── Roles (borrador / rechazados) ───────────────────────────────────────────

@router.get("/roles", response_model=list[RolListItem])
async def listar(
    request: Request,
    categoria: str | None = None,
    tipo: str | None = None,
    anio: int | None = None,
    mes: int | None = None,
    db: AsyncSession = Depends(get_db),
    tenant=Depends(_MOD_CATEGORIAS),
    current_user: dict = Depends(get_current_user),
):
    _verificar_categoria(current_user, categoria)
    return await svc.listar_roles(
        db, _tid(current_user, request),
        status_in=["draft", "rejected"], categoria=categoria,
        categorias_in=_categorias_permitidas(current_user),
        tipo=tipo, anio=anio, mes=mes,
    )


@router.post("/roles", response_model=RolDetail, status_code=201)
async def crear(request: Request, data: RolCreate, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    _verificar_categoria(current_user, data.categoria_personal)
    try:
        return await svc.crear_rol(db, _tid(current_user, request), data, _nombre(current_user), uuid.UUID(current_user["sub"]))
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e


@router.get("/roles/{rol_id}", response_model=RolDetail)
async def obtener(request: Request, rol_id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    rol = await svc.obtener_rol_orm(db, rol_id, tid)
    if not rol:
        raise HTTPException(404, detail="Rol no encontrado")
    _verificar_categoria(current_user, rol.categoria_personal)
    return await svc.serializar_uno(db, tid, rol)


@router.get("/roles/{rol_id}/diagnostico")
async def diagnostico(request: Request, rol_id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    rol = await svc.obtener_rol_orm(db, rol_id, tid)
    if not rol:
        raise HTTPException(404, detail="Rol no encontrado")
    _verificar_categoria(current_user, rol.categoria_personal)
    return await svc.diagnosticar_rol(db, tid, rol)


@router.patch("/roles/{rol_id}", response_model=RolDetail)
async def actualizar(request: Request, rol_id: uuid.UUID, data: RolUpdate, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol(db, tid, rol_id))
    try:
        rol = await svc.actualizar_rol(db, tid, rol_id, data)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e
    if not rol:
        raise HTTPException(404, detail="Rol no encontrado")
    return rol


@router.delete("/roles/{rol_id}")
async def eliminar(request: Request, rol_id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol(db, tid, rol_id))
    try:
        ok = await svc.eliminar_rol(db, tid, rol_id)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e
    if not ok:
        raise HTTPException(404, detail="Rol no encontrado")
    return {"ok": True}


@router.post("/roles/{rol_id}/enviar", response_model=RolDetail)
async def enviar(request: Request, rol_id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol(db, tid, rol_id))
    try:
        rol = await svc.enviar_rol(db, tid, rol_id)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e
    if not rol:
        raise HTTPException(404, detail="Rol no encontrado")
    return rol


# ─── Builder anidado: personal / actividades / turnos ────────────────────────

@router.post("/roles/{rol_id}/personal", response_model=RolDetail)
async def add_personal(request: Request, rol_id: uuid.UUID, data: PersonalRequest, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol(db, tid, rol_id))
    try:
        return await svc.agregar_personal(db, tid, rol_id, data.empleado_ids)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e


@router.delete("/roles/personal/{rol_empleado_id}", response_model=RolDetail)
async def del_personal(request: Request, rol_empleado_id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol_empleado(db, tid, rol_empleado_id))
    try:
        return await svc.quitar_personal(db, tid, rol_empleado_id)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e


@router.post("/roles/personal/{rol_empleado_id}/actividades", response_model=RolDetail)
async def add_actividades(request: Request, rol_empleado_id: uuid.UUID, data: ActividadesRequest, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol_empleado(db, tid, rol_empleado_id))
    try:
        return await svc.agregar_actividades(db, tid, rol_empleado_id, data.actividad_ids)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e


@router.delete("/roles/actividades/{rol_actividad_id}", response_model=RolDetail)
async def del_actividad(request: Request, rol_actividad_id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol_actividad(db, tid, rol_actividad_id))
    try:
        return await svc.quitar_actividad(db, tid, rol_actividad_id)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e


@router.post("/roles/actividades/{rol_actividad_id}/turnos", response_model=RolDetail)
async def add_turno(request: Request, rol_actividad_id: uuid.UUID, data: TurnoRequest, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol_actividad(db, tid, rol_actividad_id))
    try:
        return await svc.agregar_turno(db, tid, rol_actividad_id, data)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e


@router.delete("/roles/turnos/{rol_turno_id}", response_model=RolDetail)
async def del_turno(request: Request, rol_turno_id: uuid.UUID, db: AsyncSession = Depends(get_db), tenant=Depends(_MOD_CATEGORIAS), current_user: dict = Depends(get_current_user)):
    tid = _tid(current_user, request)
    _verificar_categoria(current_user, await _categoria_de_rol_turno(db, tid, rol_turno_id))
    try:
        return await svc.quitar_turno(db, tid, rol_turno_id)
    except svc.ReglaNegocioError as e:
        raise _rn(e) from e
