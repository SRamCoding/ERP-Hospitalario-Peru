"""Lógica de agregación del dashboard SIGARH.

Un único punto de entrada -`get_dashboard`- que arma todo el payload que
consume el escritorio (pages/sigarh/index.vue).
"""
import uuid
from datetime import date, datetime, time, timedelta, timezone

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.sigarh.rrhh.models import Empleado, RegistroAsistencia, Justificacion
from app.sigarh.movimientos.models import CambioTurno, Papeleta
from app.sigarh.infraestructura_hosp.models import Cama
from app.tenants.modulos.submodulos import permiso_incluye

# Mismo criterio que admin/auditoria y admin/reportes: el contenedor corre
# en UTC puro, asi que date.today() "cambia de dia" entre las 19:00 y
# medianoche hora de Lima -- "Asistencia Hoy" podia mostrar 0 durante esa
# ventana aunque si hubiera asistencia marcada para el dia real en Lima, y
# el corte de "mes actual" se adelantaba un dia en la ultima noche del mes.
_ZONA_LIMA = timezone(timedelta(hours=-5))

# Vacaciones y licencias no tienen tabla propia en uso: "Tramitar Licencia" y
# "Justificación y Vacaciones" (movimientos) escriben en sigarh_justificaciones
# (rrhh), discriminando por `tipo`. Las clases Vacacion/Licencia de
# movimientos.models existen pero nunca reciben datos — leerlas aquí hacía que
# estos KPIs mostraran siempre 0 aunque hubiera vacaciones/licencias reales.

MESES_ES = ["ene", "feb", "mar", "abr", "may", "jun",
            "jul", "ago", "sep", "oct", "nov", "dic"]

ASISTENCIA_PRESENTE = ("presente", "tardanza", "justificado")


async def _count(db: AsyncSession, stmt) -> int:
    return (await db.scalar(stmt)) or 0


def _tiene_modulo(activos: list[str], modulo_base: str) -> bool:
    """True si `activos` concede el modulo completo o CUALQUIER submodulo
    suyo -- a diferencia de permiso_incluye (que exige el codigo exacto o
    su padre inmediato), esto responde "el usuario tiene ALGO de acceso a
    este modulo", que es lo que hace falta para decidir si mostrar la
    seccion del Escritorio en absoluto."""
    return any(m == modulo_base or m.startswith(f"{modulo_base}.") for m in activos)


def _rango_meses(hoy: date, cantidad: int) -> list[tuple[date, date]]:
    """Devuelve [(inicio_mes, inicio_mes_siguiente)] para los últimos `cantidad` meses."""
    rangos: list[tuple[date, date]] = []
    anio, mes = hoy.year, hoy.month
    # retroceder hasta el mes más antiguo
    for _ in range(cantidad - 1):
        mes -= 1
        if mes == 0:
            mes, anio = 12, anio - 1
    for _ in range(cantidad):
        inicio = date(anio, mes, 1)
        if mes == 12:
            fin = date(anio + 1, 1, 1)
        else:
            fin = date(anio, mes + 1, 1)
        rangos.append((inicio, fin))
        mes += 1
        if mes == 13:
            mes, anio = 1, anio + 1
    return rangos


def _rango_semanas(hoy: date, cantidad: int) -> list[tuple[date, date]]:
    """Devuelve [(lunes, domingo)] para las últimas `cantidad` semanas (incluida la actual)."""
    lunes_actual = hoy - timedelta(days=hoy.weekday())
    rangos: list[tuple[date, date]] = []
    for i in range(cantidad - 1, -1, -1):
        lunes = lunes_actual - timedelta(weeks=i)
        rangos.append((lunes, lunes + timedelta(days=6)))
    return rangos


async def get_dashboard(db: AsyncSession, tenant_id: uuid.UUID, active_modules: list[str] | None = None) -> dict:
    """`active_modules` viene del JWT de la sesion (mismo campo que ya usa
    require_module_jwt en el resto de routers SIGARH). Antes este endpoint
    no exigia ningun modulo y devolvia KPIs de RRHH/movimientos/camas del
    hospital COMPLETO sin importar el perfil de quien preguntara -- una
    cuenta con acceso solo a Camas podia ver conteos de empleados,
    solicitudes pendientes, etc. que su perfil no deberia mostrarle. Cada
    seccion ahora se calcula (y se expone) solo si el perfil tiene ALGO de
    acceso al modulo dueño de esos datos; si no, esa parte del payload
    queda en su valor vacio/cero y `acceso.*` avisa al frontend para que
    oculte la seccion en vez de mostrar un cero que parece un dato real.
    `active_modules=None` (compatibilidad con llamadores que no lo pasen)
    se trata como "sin modulos" -- todo oculto, nunca "todo visible" por
    defecto."""
    activos = active_modules or []
    acceso_rrhh = _tiene_modulo(activos, "sigarh_recursos_humanos")
    acceso_movimientos = _tiene_modulo(activos, "sigarh_movimientos")
    acceso_camas = permiso_incluye(activos, "sigarh_infraestructura_hosp.camas")

    # Mismo problema que ya se corrigio en movimientos: acceso_rrhh se
    # activaba con CUALQUIER submodulo de RRHH (hasta "feriados", que no
    # tiene nada que ver con empleados/asistencia/justificaciones), y esa
    # unica bandera desbloqueaba TODOS los indicadores de la seccion. Cada
    # bloque ahora se autoriza contra su propio submodulo.
    acceso_empleados = permiso_incluye(activos, "sigarh_recursos_humanos.empleados")
    acceso_asistencia = permiso_incluye(activos, "sigarh_recursos_humanos.asistencia")
    acceso_justificaciones = permiso_incluye(activos, "sigarh_recursos_humanos.justificaciones")

    # Antes cualquier submodulo de "sigarh_movimientos" (incluso solo
    # papeletas_tramitar) desbloqueaba TODA la seccion de movimientos --
    # conteos y, peor, nombres/fechas de ultimas vacaciones y licencias de
    # otros empleados que ese perfil no deberia poder ver. Cada indicador
    # ahora se autoriza contra su propio submodulo especifico.
    acceso_vacaciones = permiso_incluye(activos, "sigarh_movimientos.vacaciones")
    acceso_licencias = (
        permiso_incluye(activos, "sigarh_movimientos.licencias_tramitar")
        or permiso_incluye(activos, "sigarh_movimientos.licencias_estado")
    )
    acceso_papeletas = (
        permiso_incluye(activos, "sigarh_movimientos.papeletas_tramitar")
        or permiso_incluye(activos, "sigarh_movimientos.papeletas_estado")
    )
    acceso_cambios_turno = (
        permiso_incluye(activos, "sigarh_movimientos.cambio_turno_tramitar")
        or permiso_incluye(activos, "sigarh_movimientos.cambio_turno_estado")
    )

    hoy = datetime.now(_ZONA_LIMA).date()
    inicio_mes = hoy.replace(day=1)
    fin_mes = (inicio_mes + timedelta(days=32)).replace(day=1)

    # ── Empleados / asistencia (requiere sigarh_recursos_humanos) ──────────
    total_empleados = empleados_activos = empleados_inactivos = 0
    genero_m = genero_f = 0
    asistencia_hoy = ausentes_hoy = 0
    porcentaje_asistencia = None
    empleados_por_mes: list[dict] = []
    asistencia_semanal: list[dict] = []

    if acceso_empleados:
        # 4 queries (total/activos/genero_m/genero_f) colapsadas en 1 sola
        # con conteos condicionales.
        fila_emp = (await db.execute(select(
            func.count(Empleado.id),
            func.count(Empleado.id).filter(Empleado.is_active.is_(True)),
            func.count(Empleado.id).filter(Empleado.sexo == "M"),
            func.count(Empleado.id).filter(Empleado.sexo == "F"),
        ).where(Empleado.tenant_id == tenant_id))).one()
        total_empleados, empleados_activos, genero_m, genero_f = fila_emp
        empleados_inactivos = total_empleados - empleados_activos

        # 6 queries (una por mes) colapsadas en 1 sola con GROUP BY --
        # mismo dato, una sola ida a la base en vez de seis.
        rango6 = _rango_meses(hoy, 6)
        filas_emp_mes = (await db.execute(
            select(func.date_trunc("month", Empleado.created_at).label("mes"), func.count(Empleado.id))
            .where(
                Empleado.tenant_id == tenant_id,
                Empleado.created_at >= datetime.combine(rango6[0][0], time.min),
                Empleado.created_at < datetime.combine(rango6[-1][1], time.min),
            )
            .group_by("mes")
        )).all()
        mapa_emp_mes = {fila.mes.date(): fila.count for fila in filas_emp_mes}
        for inicio, fin in rango6:
            empleados_por_mes.append({
                "label": MESES_ES[inicio.month - 1], "anio": inicio.year,
                "valor": mapa_emp_mes.get(inicio, 0),
            })

    if acceso_asistencia:
        fila_asis_hoy = (await db.execute(select(
            func.count(RegistroAsistencia.id).filter(RegistroAsistencia.estado.in_(ASISTENCIA_PRESENTE)),
            func.count(RegistroAsistencia.id).filter(RegistroAsistencia.estado == "ausente"),
        ).where(RegistroAsistencia.tenant_id == tenant_id, RegistroAsistencia.fecha == hoy))).one()
        asistencia_hoy, ausentes_hoy = fila_asis_hoy
        # min(...,100): sin registro unico tenant_id+empleado_id+fecha en
        # RegistroAsistencia, un duplicado (o un empleado desactivado el
        # mismo dia que ya tenia un registro "presente") puede inflar el
        # numerador por encima de empleados_activos -- la barra visual del
        # frontend ya se limitaba a 100%, pero el numero en texto no.
        # (Si el perfil no tiene acceso a empleados, empleados_activos
        # queda en 0 y el porcentaje se muestra en 0% en vez de dividir
        # por cero -- no hay forma de calcularlo sin esa seccion.)
        porcentaje_asistencia = min(round(asistencia_hoy / empleados_activos * 100, 1), 100.0) if acceso_empleados and empleados_activos else None

        # 10 queries (5 semanas x presentes/ausentes) colapsadas en 1 con
        # GROUP BY fecha; se agrupan por semana en Python.
        semanas = _rango_semanas(hoy, 5)
        filas_asis = (await db.execute(
            select(
                RegistroAsistencia.fecha,
                func.count(RegistroAsistencia.id).filter(RegistroAsistencia.estado.in_(ASISTENCIA_PRESENTE)),
                func.count(RegistroAsistencia.id).filter(RegistroAsistencia.estado == "ausente"),
            )
            .where(
                RegistroAsistencia.tenant_id == tenant_id,
                RegistroAsistencia.fecha >= semanas[0][0], RegistroAsistencia.fecha <= semanas[-1][1],
            )
            .group_by(RegistroAsistencia.fecha)
        )).all()
        for lunes, domingo in semanas:
            presentes = sum(p for f, p, a in filas_asis if lunes <= f <= domingo)
            ausentes = sum(a for f, p, a in filas_asis if lunes <= f <= domingo)
            asistencia_semanal.append({
                "label": lunes.strftime("%d/%m"),
                "presentes": presentes, "ausentes": ausentes, "total": presentes + ausentes,
            })

    def justif(tipo, *extra):
        return select(func.count(Justificacion.id)).where(
            Justificacion.tenant_id == tenant_id, Justificacion.tipo == tipo, *extra)

    # "Por revisar en RRHH" en la UI -- se gatea con el submodulo
    # justificaciones especificamente, no con RRHH en general (aunque
    # Justificacion tambien registre tipo=vacacion/licencia; esos conteos
    # puntuales SI van con movimientos, ver abajo).
    justificaciones_pendientes = 0
    if acceso_justificaciones:
        justificaciones_pendientes = await _count(db, select(func.count(Justificacion.id)).where(
            Justificacion.tenant_id == tenant_id, Justificacion.estado == "pendiente"))

    # ── Movimientos (requiere sigarh_movimientos) ───────────────────────────
    mov_mes = {"vacaciones": 0, "licencias": 0, "papeletas": 0, "cambios_turno": 0}
    pendientes = {"vacaciones": 0, "licencias": 0, "papeletas": 0, "cambios_turno": 0}
    solicitudes_pendientes = 0
    en_vacaciones = en_licencia = 0
    tendencias_solicitudes: list[dict] = []
    ultimas_vacaciones: list[dict] = []
    ultimas_licencias: list[dict] = []

    if acceso_movimientos:
        mov_mes = {
            "vacaciones": await _count(db, justif("vacacion", Justificacion.fecha_inicio >= inicio_mes, Justificacion.fecha_inicio < fin_mes)) if acceso_vacaciones else 0,
            "licencias": await _count(db, justif("licencia", Justificacion.fecha_tramite >= inicio_mes, Justificacion.fecha_tramite < fin_mes)) if acceso_licencias else 0,
            "papeletas": await _count(db, select(func.count(Papeleta.id)).where(
                Papeleta.tenant_id == tenant_id, Papeleta.fecha_tramite >= inicio_mes, Papeleta.fecha_tramite < fin_mes)) if acceso_papeletas else 0,
            "cambios_turno": await _count(db, select(func.count(CambioTurno.id)).where(
                CambioTurno.tenant_id == tenant_id, CambioTurno.fecha_original >= inicio_mes, CambioTurno.fecha_original < fin_mes)) if acceso_cambios_turno else 0,
        }

        pendientes = {
            "vacaciones": await _count(db, justif("vacacion", Justificacion.estado == "pendiente")) if acceso_vacaciones else 0,
            "licencias": await _count(db, justif("licencia", Justificacion.estado == "pendiente")) if acceso_licencias else 0,
            "papeletas": await _count(db, select(func.count(Papeleta.id)).where(
                Papeleta.tenant_id == tenant_id, Papeleta.estado == "pendiente")) if acceso_papeletas else 0,
            "cambios_turno": await _count(db, select(func.count(CambioTurno.id)).where(
                CambioTurno.tenant_id == tenant_id, CambioTurno.estado == "pendiente")) if acceso_cambios_turno else 0,
        }
        solicitudes_pendientes = sum(pendientes.values())

        if acceso_vacaciones:
            en_vacaciones = await _count(db, select(func.count(func.distinct(Justificacion.empleado_id))).where(
                Justificacion.tenant_id == tenant_id, Justificacion.tipo == "vacacion",
                Justificacion.estado == "aprobado",
                Justificacion.fecha_inicio <= hoy,
                Justificacion.fecha_fin >= hoy,
            ))
        if acceso_licencias:
            en_licencia = await _count(db, select(func.count(func.distinct(Justificacion.empleado_id))).where(
                Justificacion.tenant_id == tenant_id, Justificacion.tipo == "licencia",
                Justificacion.estado == "aprobado",
                Justificacion.fecha_inicio <= hoy,
                Justificacion.fecha_fin >= hoy,
            ))

        # 24 queries (6 meses x 4 tipos) colapsadas en hasta 4 -- una
        # consulta GROUP BY por mes en vez de una por (mes, tipo).
        rango6b = _rango_meses(hoy, 6)
        ini6, fin6 = rango6b[0][0], rango6b[-1][1]
        mapa_vac, mapa_lic, mapa_pap, mapa_ct = {}, {}, {}, {}
        if acceso_vacaciones:
            filas = (await db.execute(
                select(func.date_trunc("month", Justificacion.fecha_inicio).label("mes"), func.count(Justificacion.id))
                .where(Justificacion.tenant_id == tenant_id, Justificacion.tipo == "vacacion",
                       Justificacion.fecha_inicio >= ini6, Justificacion.fecha_inicio < fin6)
                .group_by("mes")
            )).all()
            mapa_vac = {f.mes.date(): f.count for f in filas}
        if acceso_licencias:
            filas = (await db.execute(
                select(func.date_trunc("month", Justificacion.fecha_tramite).label("mes"), func.count(Justificacion.id))
                .where(Justificacion.tenant_id == tenant_id, Justificacion.tipo == "licencia",
                       Justificacion.fecha_tramite >= ini6, Justificacion.fecha_tramite < fin6)
                .group_by("mes")
            )).all()
            mapa_lic = {f.mes.date(): f.count for f in filas}
        if acceso_papeletas:
            filas = (await db.execute(
                select(func.date_trunc("month", Papeleta.fecha_tramite).label("mes"), func.count(Papeleta.id))
                .where(Papeleta.tenant_id == tenant_id, Papeleta.fecha_tramite >= ini6, Papeleta.fecha_tramite < fin6)
                .group_by("mes")
            )).all()
            mapa_pap = {f.mes.date(): f.count for f in filas}
        if acceso_cambios_turno:
            filas = (await db.execute(
                select(func.date_trunc("month", CambioTurno.fecha_original).label("mes"), func.count(CambioTurno.id))
                .where(CambioTurno.tenant_id == tenant_id, CambioTurno.fecha_original >= ini6, CambioTurno.fecha_original < fin6)
                .group_by("mes")
            )).all()
            mapa_ct = {f.mes.date(): f.count for f in filas}
        for inicio, fin in rango6b:
            v, l, p, c = mapa_vac.get(inicio, 0), mapa_lic.get(inicio, 0), mapa_pap.get(inicio, 0), mapa_ct.get(inicio, 0)
            tendencias_solicitudes.append({
                "label": MESES_ES[inicio.month - 1], "anio": inicio.year,
                "vacaciones": v, "licencias": l, "papeletas": p, "cambios_turno": c,
                "total": v + l + p + c,
            })

        if acceso_vacaciones:
            res_vac = await db.execute(
                select(Justificacion, Empleado)
                .join(Empleado, Empleado.id == Justificacion.empleado_id)
                .where(Justificacion.tenant_id == tenant_id, Justificacion.tipo == "vacacion")
                .order_by(Justificacion.created_at.desc()).limit(5)
            )
            ultimas_vacaciones = [
                {
                    "id": str(v.id),
                    "empleado_nombre": e.nombre_completo,
                    "tipo": v.tipo,
                    "fecha_inicio": str(v.fecha_inicio),
                    "fecha_fin": str(v.fecha_fin),
                    "estado": v.estado,
                }
                for v, e in res_vac.all()
            ]

        if acceso_licencias:
            res_lic = await db.execute(
                select(Justificacion, Empleado)
                .join(Empleado, Empleado.id == Justificacion.empleado_id)
                .where(Justificacion.tenant_id == tenant_id, Justificacion.tipo == "licencia")
                .order_by(Justificacion.created_at.desc()).limit(5)
            )
            ultimas_licencias = [
                {
                    "id": str(l.id),
                    "empleado_nombre": e.nombre_completo,
                    "fecha_tramite": str(l.fecha_tramite),
                    "fecha_inicio": str(l.fecha_inicio),
                    "fecha_fin": str(l.fecha_fin),
                    "estado": l.estado,
                }
                for l, e in res_lic.all()
            ]

    # ── Camas (requiere sigarh_infraestructura_hosp.camas) ─────────────────
    camas_total = camas_disp = camas_ocup = camas_mant = camas_res = 0
    if acceso_camas:
        def cama(*extra):
            return select(func.count(Cama.id)).where(Cama.tenant_id == tenant_id, *extra)

        camas_total = await _count(db, cama())
        camas_disp = await _count(db, cama(Cama.estado == "DISPONIBLE"))
        camas_ocup = await _count(db, cama(Cama.estado == "OCUPADA"))
        camas_mant = await _count(db, cama(Cama.estado == "MANTENIMIENTO"))
        camas_res = await _count(db, cama(Cama.estado == "RESERVADA"))

    return {
        "fecha": str(hoy),
        "acceso": {
            "rrhh": acceso_rrhh,
            "movimientos": acceso_movimientos,
            "camas": acceso_camas,
            "vacaciones": acceso_vacaciones,
            "licencias": acceso_licencias,
            "papeletas": acceso_papeletas,
            "cambios_turno": acceso_cambios_turno,
            "empleados": acceso_empleados,
            "asistencia": acceso_asistencia,
            "justificaciones": acceso_justificaciones,
        },
        "kpis": {
            "total_empleados": total_empleados,
            "empleados_activos": empleados_activos,
            "empleados_inactivos": empleados_inactivos,
            "asistencia_hoy": asistencia_hoy,
            "ausentes_hoy": ausentes_hoy,
            "porcentaje_asistencia": porcentaje_asistencia,
            "solicitudes_pendientes": solicitudes_pendientes,
            "justificaciones_pendientes": justificaciones_pendientes,
        },
        "movimientos_mes": mov_mes,
        "pendientes": pendientes,
        "camas": {
            "total": camas_total,
            "disponibles": camas_disp,
            "ocupadas": camas_ocup,
            "mantenimiento": camas_mant,
            "reservadas": camas_res,
            "porcentaje_ocupacion": round(camas_ocup / camas_total * 100, 1) if camas_total else 0.0,
        },
        "distribucion_genero": {
            "masculino": genero_m,
            "femenino": genero_f,
            "sin_registrar": max(total_empleados - genero_m - genero_f, 0),
        },
        "distribucion_estado": {
            "activos": empleados_activos,
            "inactivos": empleados_inactivos,
            "en_vacaciones": en_vacaciones,
            "en_licencia": en_licencia,
        },
        "empleados_por_mes": empleados_por_mes,
        "asistencia_semanal": asistencia_semanal,
        "tendencias_solicitudes": tendencias_solicitudes,
        "ultimas_vacaciones": ultimas_vacaciones,
        "ultimas_licencias": ultimas_licencias,
    }
