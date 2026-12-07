import uuid
from datetime import date, datetime, timedelta

from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.timezone import hoy_lima

from app.sigarh.rrhh.models import (
    Empleado, Especialidad, CatalogoEspecialidad, EmpleadoEspecialidad,
    DiasFeriado, MotivoJustificacion, Tolerancia,
    RegistroAsistencia, Justificacion,
)
from app.sigarh.mantenimiento.models import (
    TipoTrabajador, GrupoOcupacional, Dependencia, HorarioGuardia,
)
from app.sigarh.rrhh.especialidades_catalogo import RECOMENDADAS_POR_NIVEL, oferta_id
from app.tenants.hospitales.models import Tenant


class ReglaNegocioError(Exception):
    """Operación bloqueada por regla de negocio -> HTTP 409."""


def _cols(obj) -> dict:
    return {k: v for k, v in obj.__dict__.items() if not k.startswith("_")}


def _min(hhmm: str | None) -> int | None:
    if not hhmm or ":" not in hhmm:
        return None
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def _hhmm(mins: int) -> str:
    mins = max(0, mins)
    return f"{mins // 60:02d}:{mins % 60:02d}"


# ─── Empleados ────────────────────────────────────────────────────────────────

_EMP_OPTS = (selectinload(Empleado.especialidades).selectinload(EmpleadoEspecialidad.especialidad),)


async def listar_empleados(db: AsyncSession, tenant_id: uuid.UUID, limit: int = 3000, offset: int = 0) -> list[Empleado]:
    # A diferencia de asistencia/justificaciones/movimientos (listas
    # transaccionales que crecen sin límite con el tiempo), Empleados es un
    # catálogo de referencia: muchas pantallas (selectores de formularios,
    # tarjetas de estadísticas) necesitan genuinamente el catálogo
    # completo, no una página. El límite por defecto se mantiene generoso
    # (un hospital real rara vez supera unos pocos miles de empleados) en
    # vez de forzar a cada pantalla a pedir `?limit=` explícito.
    limit = max(1, min(limit, 5000))
    result = await db.execute(
        select(Empleado).where(Empleado.tenant_id == tenant_id)
        .order_by(Empleado.apellido_paterno, Empleado.id)
        .offset(offset).limit(limit)
    )
    return result.scalars().all()


async def obtener_empleado(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> Empleado | None:
    result = await db.execute(
        select(Empleado).options(*_EMP_OPTS).where(Empleado.id == id, Empleado.tenant_id == tenant_id).execution_options(populate_existing=True)
    )
    return result.scalar_one_or_none()


async def obtener_empleado_por_dni(db: AsyncSession, dni: str, tenant_id: uuid.UUID) -> Empleado | None:
    result = await db.execute(
        select(Empleado).options(*_EMP_OPTS).where(Empleado.dni == dni, Empleado.tenant_id == tenant_id)
    )
    return result.scalar_one_or_none()


async def _correo_duplicado(db: AsyncSession, tenant_id: uuid.UUID, correo: str, excluir: uuid.UUID | None = None) -> bool:
    q = select(func.count()).select_from(Empleado).where(
        Empleado.tenant_id == tenant_id, func.lower(Empleado.correo) == correo.lower()
    )
    if excluir:
        q = q.where(Empleado.id != excluir)
    return bool(await db.scalar(q))


async def crear_empleado(db: AsyncSession, tenant_id: uuid.UUID, data) -> Empleado:
    if data.correo and await _correo_duplicado(db, tenant_id, data.correo):
        raise ReglaNegocioError(f"Ya existe un empleado con el correo {data.correo}.")
    await validar_vinculo_laboral(db, data.model_dump())
    await validar_referencias_empleado(db, tenant_id, data.model_dump())
    await validar_tipo_nivel_empleado(db, data.model_dump())
    await _validar_profesion_empleado(db, tenant_id, data.model_dump())
    empleado = Empleado(tenant_id=tenant_id, **data.model_dump(exclude={"especialidades"}))
    db.add(empleado)
    await db.flush()
    await sincronizar_especialidades_empleado(db, empleado, data.especialidades)
    await db.commit()
    return await obtener_empleado(db, empleado.id, tenant_id)


async def actualizar_empleado(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> Empleado | None:
    empleado = await obtener_empleado(db, id, tenant_id)
    if not empleado:
        return None
    cambios = data.model_dump(exclude_unset=True)
    especialidades = cambios.pop("especialidades", None)
    from app.sigarh.rrhh.vigencia_laboral import validar_fechas_laborales
    error_fechas = validar_fechas_laborales(cambios, empleado)
    if error_fechas:
        raise ReglaNegocioError(error_fechas)
    await validar_vinculo_laboral(db, cambios)
    await validar_referencias_empleado(db, tenant_id, cambios, empleado)
    await validar_tipo_nivel_empleado(db, cambios, empleado)
    await _validar_profesion_empleado(db, tenant_id, cambios, empleado)
    if cambios.get("correo") and await _correo_duplicado(db, tenant_id, cambios["correo"], excluir=id):
        raise ReglaNegocioError(f"Ya existe un empleado con el correo {cambios['correo']}.")
    for f, v in cambios.items():
        setattr(empleado, f, v)
    if especialidades is not None:
        from app.sigarh.rrhh.schemas import EmpleadoEspecialidadCreate
        await sincronizar_especialidades_empleado(db, empleado, [EmpleadoEspecialidadCreate(**e) for e in especialidades])
    await db.commit()
    return await obtener_empleado(db, id, tenant_id)


async def eliminar_empleado(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    empleado = await obtener_empleado(db, id, tenant_id)
    if not empleado:
        return False
    await db.delete(empleado)
    await db.commit()
    return True


# ─── Especialidades del empleado ──────────────────────────────────────────────

async def agregar_especialidad(db: AsyncSession, empleado_id: uuid.UUID, data) -> EmpleadoEspecialidad:
    from app.sigarh.mantenimiento.models import Profesion
    empleado = await db.get(Empleado, empleado_id)
    profesion = await db.get(Profesion, empleado.profesion_id) if empleado and empleado.profesion_id else None
    if not profesion or profesion.codigo != "MED":
        raise ReglaNegocioError("Selecciona la profesion Medico Cirujano para asignar especialidades CONAREME.")
    especialidad = await db.get(Especialidad, data.especialidad_id)
    if not especialidad or especialidad.tenant_id != empleado.tenant_id or not especialidad.is_active:
        raise ReglaNegocioError("La especialidad no existe o esta inactiva en este hospital.")
    duplicate = await db.scalar(select(EmpleadoEspecialidad.id).where(
        EmpleadoEspecialidad.empleado_id == empleado_id,
        EmpleadoEspecialidad.especialidad_id == data.especialidad_id,
    ))
    if duplicate:
        raise ReglaNegocioError("La especialidad ya esta asignada al empleado.")
    esp = EmpleadoEspecialidad(empleado_id=empleado_id, **data.model_dump())
    db.add(esp)
    await db.commit()
    res = await db.execute(
        select(EmpleadoEspecialidad)
        .options(selectinload(EmpleadoEspecialidad.especialidad))
        .where(EmpleadoEspecialidad.id == esp.id)
    )
    return res.scalar_one()


async def eliminar_especialidad(db: AsyncSession, id: uuid.UUID, empleado_id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    esp = await db.scalar(select(EmpleadoEspecialidad).join(Empleado).where(
        EmpleadoEspecialidad.id == id, EmpleadoEspecialidad.empleado_id == empleado_id, Empleado.tenant_id == tenant_id))
    if not esp:
        return False
    await db.delete(esp)
    await db.commit()
    return True


async def sincronizar_especialidades_empleado(db, empleado, datos):
    """Valida el conjunto completo antes de modificarlo; el llamante hace commit."""
    from app.sigarh.mantenimiento.models import Profesion
    profesion = await db.get(Profesion, empleado.profesion_id) if empleado.profesion_id else None
    if datos and (not profesion or profesion.codigo != "MED"):
        raise ReglaNegocioError("Solo Medico Cirujano puede registrar especialidades CONAREME.")
    ids = [d.especialidad_id for d in datos]
    if len(ids) != len(set(ids)):
        raise ReglaNegocioError("No se puede repetir una especialidad del empleado.")
    for d in datos:
        esp = await db.get(Especialidad, d.especialidad_id)
        if not esp or esp.tenant_id != empleado.tenant_id or not esp.is_active:
            raise ReglaNegocioError("La especialidad no existe o esta inactiva en este hospital.")
    existentes = {e.especialidad_id: e for e in (await db.scalars(select(EmpleadoEspecialidad).where(EmpleadoEspecialidad.empleado_id == empleado.id))).all()}
    for d in datos:
        item = existentes.pop(d.especialidad_id, None)
        if item:
            for key, value in d.model_dump(exclude={"especialidad_id"}).items():
                setattr(item, key, value)
        else:
            db.add(EmpleadoEspecialidad(empleado_id=empleado.id, **d.model_dump()))
    for item in existentes.values():
        await db.delete(item)


# ─── Catálogo de Especialidades ───────────────────────────────────────────────

async def _serializar_especialidades(db: AsyncSession, tenant_id: uuid.UUID, items: list[Especialidad]) -> list[dict]:
    if not items:
        return []
    conteos = dict((await db.execute(
        select(EmpleadoEspecialidad.especialidad_id, func.count(func.distinct(EmpleadoEspecialidad.empleado_id)))
        .join(Empleado, Empleado.id == EmpleadoEspecialidad.empleado_id)
        .where(Empleado.tenant_id == tenant_id)
        .group_by(EmpleadoEspecialidad.especialidad_id)
    )).all())
    catalogs = {c.id: c for c in (await db.scalars(select(CatalogoEspecialidad))).all()}
    offers = {e.id: e for e in (await db.scalars(
        select(Especialidad).where(Especialidad.tenant_id == tenant_id)
    )).all()}
    from app.core.tenant_db import get_tenant_by_id
    hospital = await get_tenant_by_id(tenant_id)
    hospital_level = hospital.hospital_level if hospital else None
    recommended = RECOMENDADAS_POR_NIVEL.get(hospital_level, set())
    result = []
    for e in items:
        cat = catalogs.get(e.catalogo_id)
        parent_offer = offers.get(e.parent_id)
        result.append({
            **_cols(e), "medicos_asignados": conteos.get(e.id, 0),
            "tipo": e.tipo,
            "parent_id": e.parent_id,
            "parent_nombre": parent_offer.nombre if parent_offer else None,
            "requisitos": cat.requisitos if cat else None,
            "fuente": cat.fuente if cat else None,
            "norma": cat.norma if cat else None,
            "fuente_url": cat.fuente_url if cat else None,
            "es_oficial": bool(cat),
            "recomendada_nivel": bool(cat and cat.tipo == "especialidad" and cat.nombre in recommended),
            "hospital_level": hospital_level,
        })
    return result


async def listar_especialidades(db: AsyncSession, tenant_id: uuid.UUID, active_only: bool = False) -> list[dict]:
    query = select(Especialidad).where(Especialidad.tenant_id == tenant_id)
    if active_only:
        query = query.where(Especialidad.is_active.is_(True))
    items = (await db.execute(query.order_by(Especialidad.nombre))).scalars().all()
    return await _serializar_especialidades(db, tenant_id, items)


async def _esp_orm(db, id, tenant_id):
    return await db.scalar(select(Especialidad).where(Especialidad.id == id, Especialidad.tenant_id == tenant_id))


async def crear_especialidad(db: AsyncSession, tenant_id: uuid.UUID, data) -> dict:
    payload = data.model_dump()
    parent_id = payload.get("parent_id")
    if payload["tipo"] == "subespecialidad":
        parent = await _esp_orm(db, parent_id, tenant_id)
        if not parent or parent.tipo != "especialidad":
            raise ReglaNegocioError("La especialidad principal no existe en este hospital.")
    duplicate = await db.scalar(select(Especialidad.id).where(
        Especialidad.tenant_id == tenant_id,
        func.lower(Especialidad.nombre) == payload["nombre"].lower(),
        Especialidad.tipo == payload["tipo"],
    ))
    if duplicate:
        raise ReglaNegocioError("Ya existe un registro del mismo tipo con ese nombre.")
    esp = Especialidad(tenant_id=tenant_id, **payload)
    db.add(esp)
    await db.commit()
    return (await _serializar_especialidades(db, tenant_id, [esp]))[0]


async def actualizar_especialidad(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    esp = await _esp_orm(db, id, tenant_id)
    if not esp:
        return None
    cambios = data.model_dump(exclude_unset=True)
    if esp.catalogo_id:
        cambios = {f: v for f, v in cambios.items() if f in {"is_active", "descripcion"}}
    elif cambios.get("tipo") == "subespecialidad" or (
        "tipo" not in cambios and esp.tipo == "subespecialidad"
    ):
        parent_id = cambios.get("parent_id", esp.parent_id)
        parent = await _esp_orm(db, parent_id, tenant_id)
        if not parent or parent.tipo != "especialidad" or parent.id == esp.id:
            raise ReglaNegocioError("Selecciona una especialidad principal válida.")
    for f, v in cambios.items():
        setattr(esp, f, v)
    await db.commit()
    return (await _serializar_especialidades(db, tenant_id, [await _esp_orm(db, id, tenant_id)]))[0]


async def eliminar_especialidad_catalogo(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    esp = await _esp_orm(db, id, tenant_id)
    if not esp:
        return False
    if esp.catalogo_id:
        raise ReglaNegocioError("Las especialidades oficiales no se eliminan; puedes desactivarlas de la cartera del hospital.")
    children = await db.scalar(select(func.count()).select_from(Especialidad).where(
        Especialidad.parent_id == id
    ))
    if children:
        raise ReglaNegocioError(
            f"No se puede eliminar: contiene {children} subespecialidad(es)."
        )
    usada = await db.scalar(select(func.count()).select_from(EmpleadoEspecialidad).where(EmpleadoEspecialidad.especialidad_id == id))
    if usada:
        raise ReglaNegocioError(f"No se puede eliminar: la especialidad está asignada a {usada} empleado(s).")
    await db.delete(esp)
    await db.commit()
    return True


async def asegurar_oferta_especialidades(db: AsyncSession, tenant_id: uuid.UUID, hospital_level: str | None) -> None:
    """Crea la configuración hospitalaria con IDs deterministas sin duplicar datos."""
    existing = set((await db.scalars(select(Especialidad.catalogo_id).where(
        Especialidad.tenant_id == tenant_id, Especialidad.catalogo_id.is_not(None)
    ))).all())
    recommended = RECOMENDADAS_POR_NIVEL.get(hospital_level, set())
    catalogs = (await db.scalars(select(CatalogoEspecialidad).where(
        CatalogoEspecialidad.is_active.is_(True)
    ).order_by(CatalogoEspecialidad.tipo, CatalogoEspecialidad.nombre))).all()
    for cat in catalogs:
        if cat.id in existing:
            continue
        active = cat.tipo == "especialidad" and cat.nombre in recommended
        db.add(Especialidad(
            id=oferta_id(tenant_id, cat.id), tenant_id=tenant_id, catalogo_id=cat.id,
            tipo=cat.tipo,
            parent_id=oferta_id(tenant_id, cat.parent_id) if cat.parent_id else None,
            nombre=cat.nombre, codigo=cat.codigo,
            descripcion="Recomendada por categoría" if active else None, is_active=active,
        ))
    await db.flush()


# ─── Días Feriados ────────────────────────────────────────────────────────────

async def listar_feriados(db: AsyncSession, tenant_id: uuid.UUID, anio: int | None = None, mes: int | None = None) -> list[DiasFeriado]:
    q = select(DiasFeriado).where(DiasFeriado.tenant_id == tenant_id)
    if anio:
        q = q.where(func.extract("year", DiasFeriado.fecha) == anio)
    if mes:
        q = q.where(func.extract("month", DiasFeriado.fecha) == mes)
    return (await db.execute(q.order_by(DiasFeriado.fecha))).scalars().all()


async def crear_feriado(db: AsyncSession, tenant_id: uuid.UUID, data) -> DiasFeriado:
    fer = DiasFeriado(tenant_id=tenant_id, **data.model_dump())
    db.add(fer)
    await db.commit()
    await db.refresh(fer)
    return fer


async def actualizar_feriado(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> DiasFeriado | None:
    fer = await db.scalar(select(DiasFeriado).where(DiasFeriado.id == id, DiasFeriado.tenant_id == tenant_id))
    if not fer:
        return None
    for f, v in data.model_dump(exclude_unset=True).items():
        setattr(fer, f, v)
    await db.commit()
    await db.refresh(fer)
    return fer


async def eliminar_feriado(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    fer = await db.scalar(select(DiasFeriado).where(DiasFeriado.id == id, DiasFeriado.tenant_id == tenant_id))
    if not fer:
        return False
    await db.delete(fer)
    await db.commit()
    return True


# ─── Motivos Justificación ────────────────────────────────────────────────────

async def _serializar_motivos(db: AsyncSession, tenant_id: uuid.UUID, items: list[MotivoJustificacion]) -> list[dict]:
    if not items:
        return []
    usos = dict((await db.execute(
        select(Justificacion.motivo_id, func.count())
        .where(Justificacion.tenant_id == tenant_id)
        .group_by(Justificacion.motivo_id)
    )).all())
    return [{**_cols(m), "usos": usos.get(m.id, 0)} for m in items]


async def listar_motivos(db: AsyncSession, tenant_id: uuid.UUID) -> list[dict]:
    items = (await db.execute(
        select(MotivoJustificacion).where(MotivoJustificacion.tenant_id == tenant_id).order_by(MotivoJustificacion.nombre)
    )).scalars().all()
    return await _serializar_motivos(db, tenant_id, items)


async def _mot_orm(db, id, tenant_id):
    return await db.scalar(select(MotivoJustificacion).where(MotivoJustificacion.id == id, MotivoJustificacion.tenant_id == tenant_id))


async def crear_motivo(db: AsyncSession, tenant_id: uuid.UUID, data) -> dict:
    mot = MotivoJustificacion(tenant_id=tenant_id, **data.model_dump())
    db.add(mot)
    await db.commit()
    await db.refresh(mot)
    return {**_cols(mot), "usos": 0}


async def actualizar_motivo(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    mot = await _mot_orm(db, id, tenant_id)
    if not mot:
        return None
    for f, v in data.model_dump(exclude_unset=True).items():
        setattr(mot, f, v)
    await db.commit()
    return (await _serializar_motivos(db, tenant_id, [await _mot_orm(db, id, tenant_id)]))[0]


async def eliminar_motivo(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    mot = await _mot_orm(db, id, tenant_id)
    if not mot:
        return False
    usado = await db.scalar(select(func.count()).select_from(Justificacion).where(Justificacion.motivo_id == id))
    if usado:
        raise ReglaNegocioError(f"No se puede eliminar: el motivo se usa en {usado} justificación(es).")
    await db.delete(mot)
    await db.commit()
    return True


# ─── Tolerancias ──────────────────────────────────────────────────────────────

async def _serializar_tolerancias(db: AsyncSession, tenant_id: uuid.UUID, items: list[Tolerancia]) -> list[dict]:
    if not items:
        return []
    deps = dict((await db.execute(
        select(Dependencia.id, Dependencia.nombre).where(Dependencia.tenant_id == tenant_id)
    )).all())
    grupos = dict((await db.execute(
        select(GrupoOcupacional.id, GrupoOcupacional.nombre).where(GrupoOcupacional.tenant_id == tenant_id)
    )).all())
    return [
        {
            **_cols(t),
            "dependencia_nombre": deps.get(t.dependencia_id),
            "grupo_ocupacional_nombre": grupos.get(t.grupo_ocupacional_id),
        }
        for t in items
    ]


async def listar_tolerancias(db: AsyncSession, tenant_id: uuid.UUID) -> list[dict]:
    items = (await db.execute(
        select(Tolerancia).where(Tolerancia.tenant_id == tenant_id).order_by(Tolerancia.created_at.desc())
    )).scalars().all()
    return await _serializar_tolerancias(db, tenant_id, items)


async def _tol_orm(db, id, tenant_id):
    return await db.scalar(select(Tolerancia).where(Tolerancia.id == id, Tolerancia.tenant_id == tenant_id))


async def _validar_referencias_tolerancia(db: AsyncSession, tenant_id: uuid.UUID, dependencia_id, grupo_ocupacional_id) -> None:
    # dependencia_id/grupo_ocupacional_id tienen ForeignKey en la BD, pero la
    # FK no filtra por tenant_id -- un id de otro hospital en la misma base
    # fisica pasaba la FK sin problema.
    if dependencia_id is not None and not await db.scalar(
        select(Dependencia.id).where(Dependencia.id == dependencia_id, Dependencia.tenant_id == tenant_id)
    ):
        raise ReglaNegocioError("La dependencia indicada no existe en este hospital.")
    if grupo_ocupacional_id is not None and not await db.scalar(
        select(GrupoOcupacional.id).where(GrupoOcupacional.id == grupo_ocupacional_id, GrupoOcupacional.tenant_id == tenant_id)
    ):
        raise ReglaNegocioError("El grupo ocupacional indicado no existe en este hospital.")


async def crear_tolerancia(db: AsyncSession, tenant_id: uuid.UUID, data) -> dict:
    payload = data.model_dump()
    await _validar_referencias_tolerancia(db, tenant_id, payload.get("dependencia_id"), payload.get("grupo_ocupacional_id"))
    tol = Tolerancia(tenant_id=tenant_id, **payload)
    db.add(tol)
    await db.commit()
    return (await _serializar_tolerancias(db, tenant_id, [await _tol_orm(db, tol.id, tenant_id)]))[0]


async def actualizar_tolerancia(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    tol = await _tol_orm(db, id, tenant_id)
    if not tol:
        return None
    cambios = data.model_dump(exclude_unset=True)
    if "dependencia_id" in cambios or "grupo_ocupacional_id" in cambios:
        await _validar_referencias_tolerancia(
            db, tenant_id,
            cambios.get("dependencia_id", tol.dependencia_id),
            cambios.get("grupo_ocupacional_id", tol.grupo_ocupacional_id),
        )
    for f, v in cambios.items():
        setattr(tol, f, v)
    await db.commit()
    return (await _serializar_tolerancias(db, tenant_id, [await _tol_orm(db, id, tenant_id)]))[0]


async def eliminar_tolerancia(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    tol = await _tol_orm(db, id, tenant_id)
    if not tol:
        return False
    await db.delete(tol)
    await db.commit()
    return True


# ─── Registro Asistencia ──────────────────────────────────────────────────────

async def _tolerancia_grupo(db: AsyncSession, tenant_id: uuid.UUID, grupo_id: uuid.UUID | None, dependencia_id: uuid.UUID | None = None) -> int:
    """Minutos de tolerancia por marcación para el grupo ocupacional (0 si no hay).

    Tolerancia se define "por dependencia y grupo ocupacional": si el
    empleado tiene dependencia_id, prioriza una tolerancia específica para
    esa dependencia+grupo; si no existe, cae a una tolerancia del grupo sin
    dependencia asignada (aplica a todas). Antes ignoraba dependencia_id por
    completo y tomaba cualquier fila del grupo (la más reciente), sin
    distinguir entre dependencias.
    """
    if not grupo_id:
        return 0
    if dependencia_id:
        val = await db.scalar(
            select(Tolerancia.minutos_tolerancia)
            .where(
                Tolerancia.tenant_id == tenant_id,
                Tolerancia.grupo_ocupacional_id == grupo_id,
                Tolerancia.dependencia_id == dependencia_id,
                Tolerancia.is_active.is_(True),
            )
            .order_by(Tolerancia.created_at.desc())
            .limit(1)
        )
        if val is not None:
            return int(val)
    val = await db.scalar(
        select(Tolerancia.minutos_tolerancia)
        .where(
            Tolerancia.tenant_id == tenant_id,
            Tolerancia.grupo_ocupacional_id == grupo_id,
            Tolerancia.dependencia_id.is_(None),
            Tolerancia.is_active.is_(True),
        )
        .order_by(Tolerancia.created_at.desc())
        .limit(1)
    )
    return int(val or 0)


async def _calcular_tardanza(db: AsyncSession, tenant_id: uuid.UUID, grupo_id, programada: str | None, real: str | None, dependencia_id=None) -> int:
    p, r = _min(programada), _min(real)
    if p is None or r is None:
        return 0
    # Ambos son "HH:MM" sin fecha -- una entrada real poco despues de
    # medianoche (ej. 00:10) para un turno programado tarde en la noche
    # (ej. 23:50) comparaba r(10) <= p(1430) y devolvia 0 (ninguna tardanza),
    # cuando en realidad llego 20 minutos tarde cruzando la medianoche. Si
    # la hora real aparenta ser MUCHO mas temprana que la programada (mas de
    # media jornada de diferencia), se asume que cruzo medianoche y se
    # corrige sumando un dia -- una llegada genuinamente anticipada (ej.
    # programada 08:00, real 07:50) nunca tiene una diferencia tan grande,
    # asi que no se confunde con este caso.
    if p - r > 12 * 60:
        r += 24 * 60
    if r <= p:
        return 0
    tol = await _tolerancia_grupo(db, tenant_id, grupo_id, dependencia_id)
    return max(0, (r - p) - tol)


def _horas_trabajadas(entrada: str | None, salida: str | None) -> str | None:
    e, s = _min(entrada), _min(salida)
    if e is None or s is None:
        return None
    diff = s - e
    if diff < 0:
        diff += 24 * 60
    return _hhmm(diff)


async def _serializar_asistencia(db: AsyncSession, tenant_id: uuid.UUID, items: list[RegistroAsistencia]) -> list[dict]:
    if not items:
        return []
    emps = {
        e.id: e for e in (await db.execute(
            select(Empleado).where(Empleado.tenant_id == tenant_id)
        )).scalars().all()
    }
    grupos = dict((await db.execute(
        select(GrupoOcupacional.id, GrupoOcupacional.nombre).where(GrupoOcupacional.tenant_id == tenant_id)
    )).all())
    horarios = dict((await db.execute(
        select(HorarioGuardia.id, HorarioGuardia.nombre).where(HorarioGuardia.tenant_id == tenant_id)
    )).all())
    out = []
    for a in items:
        emp = emps.get(a.empleado_id)
        out.append({
            **_cols(a),
            "empleado_nombre": emp.nombre_completo if emp else None,
            "grupo_ocupacional_nombre": grupos.get(a.grupo_ocupacional_id),
            "horario_guardia_nombre": horarios.get(a.horario_guardia_id),
            "horas_trabajadas": _horas_trabajadas(a.hora_entrada_real, a.hora_salida_real),
        })
    return out


async def listar_asistencia(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    fecha: date | None = None,
    empleado_id: uuid.UUID | None = None,
    grupo_ocupacional_id: uuid.UUID | None = None,
    desde: date | None = None,
    hasta: date | None = None,
    solo_tardanza: bool = False,
    page: int = 1,
    page_size: int = 25,
) -> dict:
    q = select(RegistroAsistencia).where(RegistroAsistencia.tenant_id == tenant_id)
    if fecha:
        q = q.where(RegistroAsistencia.fecha == fecha)
    if empleado_id:
        q = q.where(RegistroAsistencia.empleado_id == empleado_id)
    if grupo_ocupacional_id:
        q = q.where(RegistroAsistencia.grupo_ocupacional_id == grupo_ocupacional_id)
    if desde:
        q = q.where(RegistroAsistencia.fecha >= desde)
    if hasta:
        q = q.where(RegistroAsistencia.fecha <= hasta)
    if solo_tardanza:
        q = q.where(RegistroAsistencia.minutos_tardanza > 0)
    filtro = q.subquery()
    total, tardanzas, ausentes, minutos = (await db.execute(select(
        func.count(), func.count().filter(filtro.c.minutos_tardanza > 0),
        func.count().filter(filtro.c.estado == "ausente"), func.coalesce(func.sum(filtro.c.minutos_tardanza), 0),
    ).select_from(filtro))).one()
    # Orden estable para paginar: fecha, luego empleado e id.
    items = (await db.execute(q.order_by(RegistroAsistencia.fecha.desc(), RegistroAsistencia.empleado_id, RegistroAsistencia.id)
                              .offset((page - 1) * page_size).limit(page_size))).scalars().all()
    return {"items": await _serializar_asistencia(db, tenant_id, items), "total": total, "page": page,
            "page_size": page_size, "tardanzas": tardanzas, "ausentes": ausentes, "minutos_tardanza": int(minutos)}


async def _asis_orm(db, id, tenant_id):
    return await db.scalar(select(RegistroAsistencia).where(RegistroAsistencia.id == id, RegistroAsistencia.tenant_id == tenant_id))


async def crear_asistencia(db: AsyncSession, tenant_id: uuid.UUID, data, usuario: str | None = None) -> dict:
    payload = data.model_dump()
    empleado = await db.get(Empleado, payload.get("empleado_id"))
    tardanza = await _calcular_tardanza(
        db, tenant_id, payload.get("grupo_ocupacional_id"),
        payload.get("hora_entrada_programada"), payload.get("hora_entrada_real"),
        dependencia_id=empleado.dependencia_id if empleado else None,
    )
    asis = RegistroAsistencia(tenant_id=tenant_id, minutos_tardanza=tardanza, registrado_por=usuario, **payload)
    if tardanza > 0 and asis.estado == "presente":
        asis.estado = "tardanza"
    db.add(asis)
    await db.commit()
    return (await _serializar_asistencia(db, tenant_id, [await _asis_orm(db, asis.id, tenant_id)]))[0]


async def actualizar_asistencia(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data) -> dict | None:
    asis = await _asis_orm(db, id, tenant_id)
    if not asis:
        return None
    for f, v in data.model_dump(exclude_unset=True).items():
        setattr(asis, f, v)
    empleado = await db.get(Empleado, asis.empleado_id)
    asis.minutos_tardanza = await _calcular_tardanza(
        db, tenant_id, asis.grupo_ocupacional_id, asis.hora_entrada_programada, asis.hora_entrada_real,
        dependencia_id=empleado.dependencia_id if empleado else None,
    )
    # crear_asistencia() sincroniza estado<->tardanza al crear, pero al
    # editar (ej. corregir la hora real) solo se recalculaba el numero de
    # minutos -- el estado podia quedar "tardanza" con 0 minutos, o
    # "presente" con minutos de tardanza. Solo alterna entre presente/
    # tardanza; no toca otros estados (ausente, justificado).
    if asis.estado in ("presente", "tardanza"):
        asis.estado = "tardanza" if asis.minutos_tardanza > 0 else "presente"
    await db.commit()
    return (await _serializar_asistencia(db, tenant_id, [await _asis_orm(db, id, tenant_id)]))[0]


async def eliminar_asistencia(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID) -> bool:
    asis = await _asis_orm(db, id, tenant_id)
    if not asis:
        return False
    await db.delete(asis)
    await db.commit()
    return True


# ─── Justificaciones ──────────────────────────────────────────────────────────

async def _serializar_justificaciones(db: AsyncSession, tenant_id: uuid.UUID, items: list[Justificacion]) -> list[dict]:
    if not items:
        return []
    emps = {
        e.id: e for e in (await db.execute(select(Empleado).where(Empleado.tenant_id == tenant_id))).scalars().all()
    }
    motivos = dict((await db.execute(
        select(MotivoJustificacion.id, MotivoJustificacion.nombre).where(MotivoJustificacion.tenant_id == tenant_id)
    )).all())
    from app.sigarh.rrhh.models import VinculoLaboral
    regimenes = dict((await db.execute(select(VinculoLaboral.codigo, VinculoLaboral.regimen_nombre))).all())
    out = []
    for j in items:
        emp = emps.get(j.empleado_id)
        dias = (j.fecha_fin - j.fecha_inicio).days + 1 if j.fecha_inicio and j.fecha_fin else 0
        out.append({
            **_cols(j),
            "empleado_nombre": emp.nombre_completo if emp else None,
            "empleado_dni": emp.dni if emp else None,
            "empleado_regimen": regimenes.get(emp.vinculo_laboral_codigo) if emp else None,
            "empleado_cargo": emp.cargo_laboral if emp else None,
            "motivo_nombre": motivos.get(j.motivo_id),
            "dias": max(dias, 0),
        })
    return out


async def listar_justificaciones(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    empleado_id: uuid.UUID | None = None,
    estado: str | None = None,
    motivo_id: uuid.UUID | None = None,
    tipo: str | list[str] | None = None,
    desde: date | None = None,
    hasta: date | None = None,
    limit: int = 300,
    offset: int = 0,
) -> tuple[list[dict], int]:
    # Antes esto tope aba en 300 registros sin forma de pedir el resto -- el
    # limite ahora es solo el tamaño de pagina (con un techo de 1000), y el
    # cliente avanza con `offset` sobre el `total` real que se devuelve.
    limit = max(1, min(limit, 1000))
    q = select(Justificacion).where(Justificacion.tenant_id == tenant_id)
    if empleado_id:
        q = q.where(Justificacion.empleado_id == empleado_id)
    if estado:
        q = q.where(Justificacion.estado == estado)
    if motivo_id:
        q = q.where(Justificacion.motivo_id == motivo_id)
    if tipo:
        q = q.where(Justificacion.tipo.in_([tipo] if isinstance(tipo, str) else tipo))
    if desde:
        q = q.where(Justificacion.fecha_fin >= desde)
    if hasta:
        q = q.where(Justificacion.fecha_inicio <= hasta)
    total = await db.scalar(select(func.count()).select_from(q.subquery())) or 0
    items = (await db.execute(
        q.order_by(Justificacion.fecha_inicio.desc(), Justificacion.id).offset(offset).limit(limit)
    )).scalars().all()
    return await _serializar_justificaciones(db, tenant_id, items), total


async def resumen_justificaciones(
    db: AsyncSession,
    tenant_id: uuid.UUID,
    motivo_id: uuid.UUID | None = None,
    tipo: str | list[str] | None = None,
) -> dict:
    """Conteos por estado sobre TODO el conjunto que matchea los filtros, no
    solo la pagina que el frontend tiene cargada -- antes las tarjetas de
    resumen (Por revisar / Aprobadas / Dias aprobados) se calculaban en el
    frontend con `items.filter(...)` sobre `lista`, que solo trae una
    pagina (50 registros): con mas solicitudes pendientes que esa pagina,
    el numero mostrado no reflejaba la realidad."""
    # `dias` no es una columna real (se calcula en Python en
    # _serializar_justificaciones, ver mas abajo) -- se recalcula aca en
    # SQL con la misma formula (fecha_fin - fecha_inicio + 1 dia) para
    # poder sumarlo agregado por estado sin traer cada fila a Python.
    dias_expr = Justificacion.fecha_fin - Justificacion.fecha_inicio + 1
    q = select(Justificacion.estado, func.count(), func.sum(dias_expr)).where(
        Justificacion.tenant_id == tenant_id
    )
    if motivo_id:
        q = q.where(Justificacion.motivo_id == motivo_id)
    if tipo:
        q = q.where(Justificacion.tipo.in_([tipo] if isinstance(tipo, str) else tipo))
    filas = (await db.execute(q.group_by(Justificacion.estado))).all()
    resumen = {"pendiente": 0, "aprobado": 0, "rechazado": 0, "dias_aprobados": 0}
    for estado, cantidad, dias in filas:
        if estado in resumen:
            resumen[estado] = cantidad
        if estado == "aprobado":
            resumen["dias_aprobados"] = int(dias or 0)
    return resumen


async def _just_orm(db, id, tenant_id, for_update: bool = False, tipos_permitidos: list[str] | None = None):
    """`tipos_permitidos` restringe a los tipos de Justificacion que la ruta
    llamante esta autorizada a tocar (ej. solo "licencia" desde
    movimientos/licencias, solo "justificacion" desde rrhh/justificaciones,
    ["justificacion","vacacion"] desde movimientos/vacaciones) -- esta tabla
    es compartida por los 3 submodulos via el campo `tipo`, pero antes esta
    funcion (y todo lo que la usa: actualizar/decidir/eliminar) solo
    filtraba por id+tenant_id, sin mirar el tipo. Un usuario con acceso SOLO
    a "Tramitar Licencia" podia leer, aprobar o rechazar una vacacion o una
    justificacion de inasistencia con solo adivinar/enumerar su id -- estaba
    en el hospital correcto, pero en el submodulo equivocado. `None` (el
    default) no filtra, para no romper llamadores que ya validan el tipo
    por su cuenta o que operan sobre cualquier tipo a proposito."""
    q = select(Justificacion).where(Justificacion.id == id, Justificacion.tenant_id == tenant_id)
    if tipos_permitidos is not None:
        q = q.where(Justificacion.tipo.in_(tipos_permitidos))
    if for_update:
        # Decidir/editar/eliminar leen el estado y despues escriben segun lo
        # leido (revisar que siga "pendiente") -- sin bloquear la fila, dos
        # aprobaciones/rechazos concurrentes pueden AMBOS leer "pendiente"
        # antes de que cualquiera confirme, y la segunda escritura pisa a
        # la primera en silencio (ninguna ve el error de "ya fue decidida").
        q = q.with_for_update()
    return await db.scalar(q)


async def _validar_referencias_justificacion(db: AsyncSession, tenant_id: uuid.UUID, empleado_id, motivo_id) -> None:
    # empleado_id y motivo_id tienen ForeignKey en la BD, pero la FK no
    # filtra por tenant_id -- un id de otro hospital en la misma base fisica
    # pasaba la FK sin problema, dejando una Justificacion que aparenta ser
    # de un empleado o motivo que no pertenece a este hospital.
    if empleado_id is not None and not await db.scalar(
        select(Empleado.id).where(Empleado.id == empleado_id, Empleado.tenant_id == tenant_id)
    ):
        raise ReglaNegocioError("El empleado indicado no existe en este hospital.")
    if motivo_id is not None and not await db.scalar(
        select(MotivoJustificacion.id).where(MotivoJustificacion.id == motivo_id, MotivoJustificacion.tenant_id == tenant_id)
    ):
        raise ReglaNegocioError("El motivo indicado no existe en este hospital.")


async def crear_justificacion(db: AsyncSession, tenant_id: uuid.UUID, data, usuario: str | None = None) -> dict:
    payload = data.model_dump()
    await _validar_referencias_justificacion(db, tenant_id, payload.get("empleado_id"), payload.get("motivo_id"))
    if not payload.get("fecha_tramite"):
        payload["fecha_tramite"] = hoy_lima()
    j = Justificacion(tenant_id=tenant_id, registrado_por=usuario, **payload)
    db.add(j)
    await db.commit()
    return (await _serializar_justificaciones(db, tenant_id, [await _just_orm(db, j.id, tenant_id)]))[0]


async def decidir_justificacion(
    db: AsyncSession,
    id: uuid.UUID,
    tenant_id: uuid.UUID,
    aprobar: bool,
    revisor: str | None = None,
    motivo_rechazo: str | None = None,
    tipos_permitidos: list[str] | None = None,
) -> dict | None:
    j = await _just_orm(db, id, tenant_id, for_update=True, tipos_permitidos=tipos_permitidos)
    if not j:
        return None
    if j.estado != "pendiente":
        raise ReglaNegocioError(f"La solicitud ya fue {j.estado}, no puede volver a decidirse")
    j.estado = "aprobado" if aprobar else "rechazado"
    j.revisado_por = revisor
    j.revisado_at = datetime.utcnow()
    j.motivo_rechazo = None if aprobar else motivo_rechazo
    try:
        if aprobar:
            await _aplicar_justificacion_a_asistencia(db, tenant_id, j)
        # Antes esta decision no notificaba a nadie -- a diferencia de
        # roles_pendientes, que si lo hace en cada aprobacion/rechazo. El
        # modulo se deriva del tipo real de la solicitud (esta misma tabla
        # es compartida por RRHH/justificaciones, Movimientos/vacaciones y
        # Movimientos/licencias, ver tipos_permitidos en _just_orm) para que
        # la notificacion quede etiquetada con la pantalla correcta.
        modulo_por_tipo = {
            "justificacion": "sigarh_recursos_humanos.justificaciones",
            "vacacion": "sigarh_movimientos.vacaciones",
            "licencia": "sigarh_movimientos.licencias_tramitar",
        }
        emp = await db.get(Empleado, j.empleado_id)
        from app.sigarh.notificaciones.service import crear_notificacion_sigarh
        estado_txt = "aprobada" if aprobar else "rechazada"
        await crear_notificacion_sigarh(
            db,
            f"Solicitud de {j.tipo} {estado_txt}",
            f"{emp.nombre_completo if emp else 'Empleado'} — {j.fecha_inicio} a {j.fecha_fin}" +
            (f" — motivo: {motivo_rechazo}" if not aprobar and motivo_rechazo else ""),
            nivel="exito" if aprobar else "alerta",
            modulo=modulo_por_tipo.get(j.tipo),
        )
        await db.commit()
    except Exception:
        await db.rollback()
        raise
    return (await _serializar_justificaciones(db, tenant_id, [await _just_orm(db, id, tenant_id)]))[0]


async def _aplicar_justificacion_a_asistencia(db: AsyncSession, tenant_id: uuid.UUID, j: Justificacion) -> None:
    """Al aprobar una justificación/licencia, marca como 'justificado' la asistencia
    del empleado en cada día del rango; crea el registro si no existe.
    No hace commit propio -- decidir_justificacion() la ejecuta dentro de
    la misma transaccion que el cambio de estado, para que un fallo aca
    (o mas adelante) revierta tambien el estado ya "aprobado" en vez de
    dejarlo a medio aplicar."""
    if not j.fecha_inicio or not j.fecha_fin:
        return
    existentes = {
        a.fecha: a for a in (await db.execute(
            select(RegistroAsistencia).where(
                RegistroAsistencia.tenant_id == tenant_id,
                RegistroAsistencia.empleado_id == j.empleado_id,
                RegistroAsistencia.fecha >= j.fecha_inicio,
                RegistroAsistencia.fecha <= j.fecha_fin,
            )
        )).scalars().all()
    }
    d = j.fecha_inicio
    while d <= j.fecha_fin:
        a = existentes.get(d)
        if a:
            a.estado = "justificado"
        else:
            db.add(RegistroAsistencia(
                tenant_id=tenant_id, empleado_id=j.empleado_id, fecha=d,
                estado="justificado", observacion=f"Justificación #{str(j.id)[:8]}",
            ))
        d += timedelta(days=1)


async def actualizar_justificacion(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, data, tipos_permitidos: list[str] | None = None) -> dict | None:
    j = await _just_orm(db, id, tenant_id, for_update=True, tipos_permitidos=tipos_permitidos)
    if not j:
        return None
    if j.estado != "pendiente":
        raise ReglaNegocioError(f"La solicitud ya fue {j.estado}; no se puede editar")
    cambios = data if isinstance(data, dict) else data.model_dump(exclude_unset=True)
    if "empleado_id" in cambios or "motivo_id" in cambios:
        await _validar_referencias_justificacion(
            db, tenant_id,
            cambios.get("empleado_id", j.empleado_id),
            cambios.get("motivo_id", j.motivo_id),
        )
    for f, v in cambios.items():
        if hasattr(j, f):
            setattr(j, f, v)
    # El PATCH puede traer "tipo" (JustificacionUpdate lo permite) -- sin
    # esto, un PATCH desde /movimientos/licencias (tipos_permitidos=
    # ["licencia"]) podia mandar {"tipo": "vacacion"} y el registro
    # resultante quedaba fuera del ambito que la ruta llamante tiene
    # autorizado, sin que nada lo bloqueara: se valido el tipo ORIGINAL al
    # leer, pero nunca el tipo RESULTANTE despues de aplicar los cambios.
    if tipos_permitidos is not None and j.tipo not in tipos_permitidos:
        raise ReglaNegocioError("No tiene permiso para asignar este tipo de solicitud.")
    if j.fecha_inicio and j.fecha_fin and j.fecha_fin < j.fecha_inicio:
        raise ReglaNegocioError("La fecha de fin no puede ser anterior a la de inicio")
    await db.commit()
    return (await _serializar_justificaciones(db, tenant_id, [await _just_orm(db, id, tenant_id)]))[0]


async def eliminar_justificacion(db: AsyncSession, id: uuid.UUID, tenant_id: uuid.UUID, tipos_permitidos: list[str] | None = None) -> bool:
    j = await _just_orm(db, id, tenant_id, for_update=True, tipos_permitidos=tipos_permitidos)
    if not j:
        return False
    if j.estado != "pendiente":
        # Igual que actualizar_justificacion(): una solicitud ya decidida
        # no se puede tocar por la via ordinaria. Borrar una aprobada
        # dejaba la asistencia ya marcada "justificado" (ver
        # _aplicar_justificacion_a_asistencia) sin el documento de
        # respaldo que la explica -- el efecto quedaba, la decision no.
        raise ReglaNegocioError(f"La solicitud ya fue {j.estado}; no se puede eliminar")
    await db.delete(j)
    await db.commit()
    return True


async def _validar_profesion_empleado(db, tenant_id, values, empleado=None):
    from app.sigarh.mantenimiento.models import Profesion

    profession_id = values.get("profesion_id", getattr(empleado, "profesion_id", None))
    group_id = values.get("grupo_ocupacional_id", getattr(empleado, "grupo_ocupacional_id", None))
    if not profession_id:
        if values.get("habilitado_colegio", getattr(empleado, "habilitado_colegio", False)) or (empleado and empleado.especialidades):
            raise ReglaNegocioError("No se puede retirar la profesion mientras existen habilitacion o especialidades registradas.")
        return
    profession = await db.scalar(select(Profesion).where(
        Profesion.id == profession_id, Profesion.tenant_id == tenant_id,
        Profesion.is_active.is_(True),
    ))
    if not profession:
        raise ReglaNegocioError("La profesion no existe o esta inactiva.")
    if group_id != profession.grupo_ocupacional_id:
        raise ReglaNegocioError("El grupo ocupacional no corresponde a la profesion seleccionada.")
    habilitado = values.get("habilitado_colegio", getattr(empleado, "habilitado_colegio", False))
    numero = values.get("numero_colegiatura", getattr(empleado, "numero_colegiatura", None))
    if habilitado and (not profession.colegio_profesional or not numero):
        raise ReglaNegocioError("Para registrar habilitacion verificada se requiere colegio y numero de colegiatura.")
    if empleado and empleado.especialidades and profession.codigo != "MED":
        raise ReglaNegocioError("Retira las especialidades medicas antes de cambiar la profesion.")


async def validar_vinculo_laboral(db, values):
    from app.sigarh.rrhh.models import VinculoLaboral
    codigo = values.get("vinculo_laboral_codigo")
    if codigo is None:
        return
    vinculo = await db.get(VinculoLaboral, codigo)
    if not vinculo or not vinculo.is_active:
        raise ReglaNegocioError("Seleccione un regimen y condicion laboral vigentes del catalogo.")


async def validar_referencias_empleado(db, tenant_id, values, empleado=None):
    from app.sigarh.mantenimiento.models import TipoTrabajador, NivelRemunerativo, GrupoOcupacional, Departamento, Servicio
    for field, model in (("tipo_trabajador_id", TipoTrabajador), ("nivel_remunerativo_id", NivelRemunerativo), ("grupo_ocupacional_id", GrupoOcupacional), ("departamento_id", Departamento), ("servicio_id", Servicio)):
        if field not in values or values[field] is None:
            continue
        item = await db.get(model, values[field])
        if not item or item.tenant_id != tenant_id or not item.is_active:
            raise ReglaNegocioError(f"El catalogo {field} no existe, esta inactivo o pertenece a otro hospital.")
    servicio_id = values.get("servicio_id", getattr(empleado, "servicio_id", None))
    departamento_id = values.get("departamento_id", getattr(empleado, "departamento_id", None))
    if servicio_id and departamento_id:
        servicio = await db.get(Servicio, servicio_id)
        if servicio and servicio.departamento_id and servicio.departamento_id != departamento_id:
            raise ReglaNegocioError("El servicio no pertenece al departamento seleccionado.")


async def validar_tipo_nivel_empleado(db, values, empleado=None):
    from app.sigarh.mantenimiento.models import TipoTrabajador, NivelRemunerativo, Profesion
    def value(key): return values.get(key, getattr(empleado, key, None))
    tipo = await db.get(TipoTrabajador, value("tipo_trabajador_id")) if value("tipo_trabajador_id") else None
    vinculo = value("vinculo_laboral_codigo")
    if tipo and tipo.vinculos_codigos and vinculo not in tipo.vinculos_codigos:
        raise ReglaNegocioError("El tipo de trabajador no corresponde al vinculo laboral registrado.")
    nivel = await db.get(NivelRemunerativo, value("nivel_remunerativo_id")) if value("nivel_remunerativo_id") else None
    if nivel and nivel.profesion_codigo:
        profesion = await db.get(Profesion, value("profesion_id")) if value("profesion_id") else None
        if not profesion or profesion.codigo != nivel.profesion_codigo:
            raise ReglaNegocioError("El nivel remunerativo no corresponde a la profesion del trabajador.")
