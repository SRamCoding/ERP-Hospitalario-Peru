"""API de catálogos; permisos explícitos y contratos consistentes en todas las rutas."""
import uuid
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.sigarh.mantenimiento import service as svc
from app.sigarh.mantenimiento.schemas import esquema_parcial, ServicioEstructuraUpdate
from app.sigarh.mantenimiento.security import es_admin_erp, exigir_permiso
from app.tenants.hospitales.models import Tenant, TenantModule

router = APIRouter()


def get_tenant_id(user, request):
    value = user.get("tenant_id")
    if es_admin_erp(user):
        value = request.headers.get("X-Tenant-ID") or value
    try:
        return uuid.UUID(str(value))
    except (ValueError, TypeError):
        raise HTTPException(403, "Seleccione un hospital válido")


async def autorizar(request, db, user, recurso, escritura=False):
    tid = get_tenant_id(user, request)
    # Tenant/TenantModule son catálogos centrales; nunca viven en la BD
    # física del tenant (que es lo que trae `db` para rutas /sigarh/*, ver
    # core/database.py), así que se consultan en su propia sesión central.
    from app.core.database import AsyncSessionLocal
    async with AsyncSessionLocal() as central:
        hospital = await central.scalar(select(Tenant.id).where(Tenant.id == tid, Tenant.is_active.is_(True)))
        modulo = await central.scalar(select(TenantModule.id).where(
            TenantModule.tenant_id == tid, TenantModule.module_code == "sigarh_mantenimiento", TenantModule.is_active.is_(True),
        ))
    if not hospital or not modulo:
        raise HTTPException(403, "Hospital o módulo Mantenimiento inactivo")
    if es_admin_erp(user):
        # El acceso ERP admin a SIGARH reusa el mismo indicador admin_solo_lectura
        # que /admin/* (ver get_admin_user_escritura en core/dependencies.py) --
        # antes solo se aplicaba en rutas /admin, dejando que un admin de solo
        # lectura escribiera catalogos de cualquier hospital via SIGARH.
        if escritura and user.get("admin_solo_lectura"):
            raise HTTPException(403, "Tu cuenta tiene acceso de solo lectura -- no puedes realizar esta acción")
    if not es_admin_erp(user):
        if user.get("panel") != "sigarh" or not user.get("active_modules"):
            raise HTTPException(403, "Acceso restringido a SIGARH")
        # Usuarios/Perfiles/Roles del Sistema: ver la lista solo requiere el
        # submódulo (como cualquier otro catálogo); crear/editar/eliminar sí
        # exige el permiso de acción "administrar_seguridad" — antes bloqueaba
        # incluso la lectura, dejando a un rol con el submódulo pero sin el
        # permiso de acción sin poder ver nada.
        if recurso in svc.SEGURIDAD and escritura:
            exigir_permiso(user, "administrar_seguridad")
        elif escritura:
            exigir_permiso(user, "administrar_mantenimiento")
        if escritura or recurso in svc.SEGURIDAD:
            from app.tenants.modulos.submodulos import permiso_incluye
            required = "sigarh_mantenimiento." + recurso.replace("-", "_")
            if not permiso_incluye(user.get("active_modules", []), required):
                raise HTTPException(403, "Su perfil no permite este catalogo")
    return tid


def ip(request):
    return request.client.host if request.client else None


@router.get("/estructura-asistencial")
async def estructura(request: Request, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    tid = await autorizar(request, db, user, "servicios")
    return await svc.estructura_asistencial(db, tid)


@router.patch("/upss/{id}/estado")
async def estado_upss(request: Request, id: uuid.UUID, is_active: bool, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    tid = await autorizar(request, db, user, "servicios", True)
    return await svc.cambiar_estado_upss(db, tid, id, is_active)


@router.put("/servicios/{id}/estructura")
async def servicio_estructura(request: Request, id: uuid.UUID, data: ServicioEstructuraUpdate, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    tid = await autorizar(request, db, user, "servicios", True)
    return await svc.configurar_servicio(db, tid, id, data)


# Rutas auxiliares antes de los identificadores dinámicos.
def _submodulos_app(modulo_code: str) -> list[dict]:
    """Submódulos de un módulo del panel hospitalario ("app"), para el
    formulario de Roles del Sistema. Dos fuentes distintas:
    - RECURSOS (app/auth/hospital_access.py): los únicos códigos que HOY
      restringen algo de verdad -- permiso_recurso() los usa para gatear
      endpoints reales de consulta_externa/hospitalizacion. "enforced": True.
    - SUBMODULOS_APP_POR_MODULO: taxonomía informativa para el resto de
      módulos, sacada de sus routers reales pero SIN enforcement todavía
      (ver el comentario en hospital_access.py). "enforced": False, para que
      la UI lo deje explícito y no de una falsa sensación de control.
    """
    from app.auth.hospital_access import RECURSOS, SUBMODULOS_APP_POR_MODULO
    enforced = [
        {"code": r["code"].split(".", 1)[1], "label": r["label"], "enforced": True}
        for r in RECURSOS if r["code"].startswith(modulo_code + ".")
    ]
    enforced_codes = {e["code"] for e in enforced}
    informativos = [
        {**s, "enforced": False}
        for s in SUBMODULOS_APP_POR_MODULO.get(modulo_code, [])
        if s["code"] not in enforced_codes
    ]
    return enforced + informativos


@router.get("/modulos-catalogo")
async def modulos(request: Request, panel_catalogo: str = 'sigarh', db: AsyncSession = Depends(get_db), user: dict = Depends(get_current_user)):
    # OJO: este query param NO puede llamarse "panel" -- get_current_user()
    # (app/core/dependencies.py) tiene su PROPIO query param "panel" (alias
    # panel_hint) para decidir que cookie de sesion leer (access_token_sigarh
    # vs access_token_app), con prioridad sobre el header X-Panel y sobre el
    # panel inferido de la URL. Si este endpoint tambien se llamara "panel",
    # un GET a .../modulos-catalogo?panel=app pisaba silenciosamente ese
    # query hacia get_current_user, que entonces buscaba la cookie
    # access_token_app -- inexistente para una sesion SIGARH real -- y
    # rechazaba la peticion con 401 "No autenticado" SIEMPRE que se pedia el
    # catalogo del panel "app", sin importar que la sesion fuera valida.
    from app.tenants.modulos.submodulos import submodulos_de

    tid = await autorizar(request, db, user, "roles-sistema")
    if panel_catalogo not in {'sigarh','app'}: raise HTTPException(422, 'Panel inválido')
    return [{
        "id": str(m.id), "code": m.code, "name": m.name, "category": m.category, "is_active": m.is_active,
        "submodulos": [{**s, "enforced": True} for s in submodulos_de(m.code)] if panel_catalogo == 'sigarh' else _submodulos_app(m.code),
    } for m in await svc.modulos_habilitados(db, tid, panel_catalogo)]


@router.get("/personal-catalogo")
async def personal(request: Request, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    from app.sigarh.rrhh.models import Empleado
    tid = await autorizar(request, db, user, "usuarios")
    empleados = (await db.scalars(select(Empleado).where(Empleado.tenant_id == tid, Empleado.is_active.is_(True)).order_by(Empleado.apellido_paterno))).all()
    return [{"id": str(e.id), "nombre": e.nombre_completo, "grupo_ocupacional_id": str(e.grupo_ocupacional_id) if e.grupo_ocupacional_id else None} for e in empleados]


@router.get("/guardias-valorizadas/resolver")
async def tarifa(request: Request, tipo_guardia_id: uuid.UUID, fecha: date,
                 grupo_id: uuid.UUID | None = None, nivel_id: uuid.UUID | None = None,
                 db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    tid = await autorizar(request, db, user, "guardias-valorizadas")
    item = await svc.resolver_tarifa(db, tid, tipo_guardia_id, grupo_id, nivel_id, fecha)
    return {"id": str(item.id), "valor": str(item.valor), "moneda": item.moneda}


def registrar(recurso, modelo, entrada, salida):
    # entrada/parcial son clases Pydantic resueltas en tiempo de ejecución (una
    # por recurso); FastAPI las usa igual como anotación, pero un type checker
    # estático no puede verificarlas -> se silencia con type: ignore abajo.
    parcial = esquema_parcial(entrada)

    async def listar_items(request: Request, offset: int = Query(0, ge=0), limit: int = Query(200, ge=1, le=500),
                           q: str | None = Query(None, max_length=255), is_active: bool | None = None,
                           db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
        tid = await autorizar(request, db, current_user, recurso)
        items, total = await svc.listar(db, modelo, tid, offset, limit, q, is_active)
        resultado = [svc.serializar(i) for i in items]
        if recurso == 'perfiles-usuario':
            from .models import RolSistema
            roles = {r.id:r.panel for r in (await db.scalars(select(RolSistema).where(RolSistema.tenant_id == tid))).all()}
            for perfil in resultado: perfil['panel'] = roles.get(uuid.UUID(str(perfil['rol_sistema_id'])), 'sigarh') if perfil.get('rol_sistema_id') else 'sigarh'
        if recurso == 'usuarios':
            from app.auth.models import User
            from .hospital_users import salida
            query = select(User).where(User.panel == 'app')
            count_query = select(func.count()).select_from(User).where(User.panel == 'app')
            if is_active is not None:
                query = query.where(User.is_active == is_active)
                count_query = count_query.where(User.is_active == is_active)
            if q:
                query = query.where(User.email.ilike('%' + q + '%'))
                count_query = count_query.where(User.email.ilike('%' + q + '%'))
            app_total = await db.scalar(count_query) or 0
            resultado += [salida(u, tid) for u in (await db.scalars(query.offset(offset).limit(limit))).all()]
            total += app_total
        return {"items": resultado, "total": total}

    async def crear_item(request: Request, data: entrada, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):  # type: ignore[valid-type]
        tid = await autorizar(request, db, current_user, recurso, True)
        if recurso == 'usuarios' and data.panel == 'app':
            from .hospital_users import guardar
            return await guardar(db, tid, data, current_user)
        return await svc.guardar(db, recurso, tid, data, current_user, ip=ip(request))

    async def obtener_item(request: Request, id: uuid.UUID, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
        tid = await autorizar(request, db, current_user, recurso)
        if recurso == 'usuarios':
            from app.auth.models import User
            from .hospital_users import salida
            cuenta = await db.get(User, id)
            if cuenta and cuenta.panel == 'app': return salida(cuenta, tid)
        item = await svc.obtener(db, modelo, id, tid)
        if not item:
            raise HTTPException(404, "Registro no encontrado")
        if recurso == 'perfiles-usuario':
            from .models import RolSistema
            rol = await db.get(RolSistema, item.rol_sistema_id) if item.rol_sistema_id else None
            return {**svc.serializar(item), 'panel': rol.panel if rol else 'sigarh'}
        return svc.serializar(item)

    async def actualizar_item(request: Request, id: uuid.UUID, data: parcial, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):  # type: ignore[valid-type]
        tid = await autorizar(request, db, current_user, recurso, True)
        if recurso == 'usuarios':
            from app.auth.models import User
            from .hospital_users import guardar
            cuenta = await db.get(User, id)
            if cuenta and cuenta.panel == 'app': return await guardar(db, tid, data, current_user, cuenta)
        return await svc.guardar(db, recurso, tid, data, current_user, id, ip(request))

    async def eliminar_item(request: Request, id: uuid.UUID, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
        tid = await autorizar(request, db, current_user, recurso, True)
        if recurso == 'usuarios':
            from app.auth.models import User
            cuenta = await db.get(User, id)
            if cuenta and cuenta.panel == 'app':
                # El cambio de is_active ya queda auditado automaticamente por
                # el listener before_flush/after_flush (app/core/audit.py) al
                # hacer commit -- no hace falta un registro manual aparte.
                cuenta.is_active = False
                await db.commit()
                return {'ok': True}
        return await svc.eliminar(db, recurso, tid, id, current_user, ip(request))

    router.add_api_route(f"/{recurso}", listar_items, methods=["GET"], name=f"listar_{recurso}")
    router.add_api_route(f"/{recurso}", crear_item, methods=["POST"], response_model=salida, status_code=201, name=f"crear_{recurso}")
    router.add_api_route(f"/{recurso}/{{id}}", obtener_item, methods=["GET"], response_model=salida, name=f"obtener_{recurso}")
    router.add_api_route(f"/{recurso}/{{id}}", actualizar_item, methods=["PATCH"], response_model=salida, name=f"actualizar_{recurso}")
    router.add_api_route(f"/{recurso}/{{id}}", eliminar_item, methods=["DELETE"], name=f"eliminar_{recurso}")


for recurso, configuracion in svc.REGISTROS.items():
    registrar(recurso, *configuracion)
