"""Accesos efectivos: perfil actual y módulos habilitados por el hospital."""
import uuid
from fastapi import HTTPException
from sqlalchemy import select
from app.auth.models import PerfilHospital

# Set inicial con el que se sembró el rol "medico"/"enfermera" al crear el
# sistema (ver scripts/migrate_perfiles_hospital.py). Ya NO se usa como
# restricción en caliente: el alcance real de estos roles lo define el
# SystemRole.allowed_modules / RolSistema.modulos_permitidos configurado por
# el hospital en Seguridad/SIGARH, igual que para cualquier otro rol. Se
# conserva solo para no romper los scripts históricos que la importan.
MEDICO_MODULOS = {"consulta_externa.programacion", "consulta_externa.atenciones", "firma_electronica"}
ENFERMERIA_MODULOS = {
    "consulta_externa.confirmacion", "consulta_externa.triaje",
    "hospitalizacion.seguimiento",
}

async def validar_rol_hospital(central, role):
    from app.admin.roles.models import SystemRole
    rol = await central.scalar(select(SystemRole).where(SystemRole.name == role,
        SystemRole.panel == 'app', SystemRole.is_active.is_(True)))
    if not rol:
        raise HTTPException(403, "El rol hospitalario está inactivo o no existe")
    return rol


def limitar_por_rol(contexto, rol):
    from app.tenants.modulos.submodulos import permiso_incluye
    if isinstance(rol.allowed_modules, list):
        contexto['active_modules'] = [c for c in contexto['active_modules'] if permiso_incluye(rol.allowed_modules, c)]
    return contexto
RECURSOS = [
    {"code": "consulta_externa.programacion", "label": "Programación médica (lectura)"},
    {"code": "consulta_externa.atenciones", "label": "Atenciones médicas y órdenes clínicas"},
    {"code": "consulta_externa.confirmacion", "label": "Confirmación de citas"},
    {"code": "consulta_externa.triaje", "label": "Registro de triaje"},
    {"code": "consulta_externa.agendamiento", "label": "Agendamiento y gestión de agendas"},
    {"code": "hospitalizacion.seguimiento", "label": "Seguimiento de pacientes hospitalizados"},
]

# Taxonomía de sub-áreas por módulo hospitalario ("app"), para que el
# formulario de Roles del Sistema muestre el mismo nivel de detalle que
# SIGARH (ver SUBMODULOS_POR_MODULO en app/tenants/modulos/submodulos.py).
# A DIFERENCIA de RECURSOS (arriba), estos códigos son SOLO INFORMATIVOS: no
# hay ningún endpoint real que hoy verifique "modulo.subarea" para estos
# casos -- cada router hospitalario sigue exigiendo únicamente el módulo
# completo (ver require_module_jwt/require_any_module_jwt en cada router).
# Sirven para documentar el alcance de un rol y como base para conectar
# enforcement real módulo por módulo más adelante, NO restringen nada por sí
# solos. Ver /sigarh/mantenimiento/modulos-catalogo, que marca cada entrada
# con "enforced": False para dejarlo explícito en la UI.
#
# Taxonomía sacada de los endpoints reales de cada router en
# backend/app/hospital/<modulo>/router.py (agrupados por prefijo de ruta o
# por la sección que el propio router ya delimita con comentarios), no
# inventada -- "facturacion" y "seguimiento" son subconjuntos reales de
# caja/router.py y hospitalizacion/router.py respectivamente (ver los
# comentarios "Estado de Cuenta es el único item..." y "Seguimiento
# Paciente es el único item..." en esos archivos).
SUBMODULOS_APP_POR_MODULO: dict[str, list[dict[str, str]]] = {
    "admision": [
        {"code": "pacientes", "label": "Búsqueda y registro de pacientes"},
        {"code": "altas", "label": "Altas (vista de hospitalización y emergencia)"},
        {"code": "lista_espera", "label": "Lista de espera"},
        {"code": "anuncios", "label": "Anuncios"},
        {"code": "mensajito", "label": "Mensajería interna (Mensajito)"},
    ],
    "archivo_clinico": [
        {"code": "historias", "label": "Historias clínicas (listado, digitalización, exportación PDF)"},
        {"code": "movimientos", "label": "Movimientos de historias clínicas"},
        {"code": "personal", "label": "Personal de archivo clínico"},
    ],
    "auditoria": [
        {"code": "registro", "label": "Registro y detalle de auditoría"},
        {"code": "resumen", "label": "Resumen general de auditoría"},
        {"code": "reportes", "label": "Exportación de reportes de auditoría"},
    ],
    "banco_sangre": [
        {"code": "donantes", "label": "Registro de donantes"},
        {"code": "unidades_inventario", "label": "Unidades, tamizaje, fraccionamiento e inventario"},
        {"code": "solicitud_transfusional", "label": "Solicitud transfusional y dispensación"},
    ],
    "caja": [
        {"code": "cuentas", "label": "Consulta de cuentas de pacientes"},
        {"code": "sesiones", "label": "Apertura y cierre de sesión de caja"},
        {"code": "cobros", "label": "Cobros, comprobantes y reportes"},
    ],
    "emergencia": [
        {"code": "admisiones", "label": "Admisión de pacientes en emergencia"},
        {"code": "triaje", "label": "Triaje de emergencia"},
        {"code": "atenciones", "label": "Atenciones médicas de emergencia"},
        {"code": "destinos", "label": "Colas y destinos (hospitalización/referencia)"},
    ],
    "epidemiologia": [
        {"code": "notificacion", "label": "Registro de fichas de notificación (Covid, Cáncer, Diabetes, Dengue, Leptospirosis)"},
        {"code": "envio_red", "label": "Consulta y envío de fichas a la red epidemiológica"},
    ],
    "fact_config": [
        {"code": "bienes_insumos", "label": "Bienes e insumos"},
        {"code": "servicios_tarifas", "label": "Servicios y tarifas"},
    ],
    "facturacion": [
        {"code": "estado_cuenta", "label": "Consulta de estado de cuenta del paciente"},
    ],
    "farmacia": [
        {"code": "recetas", "label": "Recetas médicas y dispensación"},
        {"code": "movimientos", "label": "Movimientos de almacén (ingresos, salidas, anulaciones)"},
        {"code": "saldos", "label": "Saldos y stock de almacén"},
        {"code": "farmacotecnia", "label": "Farmacotecnia (preparados magistrales)"},
        {"code": "reportes", "label": "Reportes y exportaciones"},
    ],
    "firma_electronica": [
        {"code": "bandeja", "label": "Bandeja de firma y firmado de documentos"},
        {"code": "registros", "label": "Registro histórico de firmas"},
    ],
    "general": [
        {"code": "servicios", "label": "Catálogo de servicios"},
        {"code": "diagnosticos", "label": "Catálogo de diagnósticos (CIE)"},
        {"code": "paquetes", "label": "Catálogo de paquetes"},
    ],
    "hemodialisis": [
        {"code": "pacientes", "label": "Programa de pacientes de hemodiálisis"},
        {"code": "sesiones", "label": "Sesiones de hemodiálisis"},
    ],
    "his": [
        {"code": "formato_his", "label": "Formato HIS (reporte de atenciones)"},
        {"code": "registro_microred", "label": "Registro HIS de la MicroRed (envíos)"},
    ],
    "hospitalizacion": [
        {"code": "panel_camas", "label": "Panel de camas y catálogos"},
        {"code": "admision_emergencia", "label": "Admisión de pacientes desde emergencia"},
        {"code": "altas", "label": "Alta de hospitalización"},
        {"code": "interconsultas", "label": "Interconsultas intrahospitalarias"},
        {"code": "consentimientos", "label": "Consentimientos informados"},
        {"code": "censo_diario", "label": "Censo diario de camas"},
    ],
    "imagenes": [
        {"code": "pacientes", "label": "Búsqueda de pacientes e historial de imágenes"},
        {"code": "ordenes", "label": "Órdenes de imágenes"},
        {"code": "movimientos", "label": "Movimientos, informes y flujo de estados"},
        {"code": "reportes", "label": "Reportes y exportación"},
    ],
    "informes": [
        {"code": "reporte_medico", "label": "Reporte médico (producción por médico)"},
        {"code": "reportes_hospitalizacion", "label": "Reportes de hospitalización"},
        {"code": "gestion_cupos", "label": "Gestión de cupos"},
        {"code": "tickets_colas", "label": "Gestión de tickets y colas"},
        {"code": "externos", "label": "Informes de atenciones externas"},
    ],
    "laboratorio": [
        {"code": "pacientes", "label": "Búsqueda de pacientes e historial"},
        {"code": "ordenes", "label": "Órdenes de laboratorio"},
        {"code": "movimientos", "label": "Movimientos, resultados y flujo de estados"},
        {"code": "cupos", "label": "Cupos de atención"},
        {"code": "ficha_covid", "label": "Ficha Covid"},
        {"code": "reportes", "label": "Reportes y exportación"},
    ],
    "medicina_fisica": [
        {"code": "programas", "label": "Programas y tecnólogos asignados"},
        {"code": "programaciones", "label": "Programaciones (agenda y bloqueos)"},
        {"code": "sesiones", "label": "Sesiones de terapia"},
        {"code": "tablero_control", "label": "Tablero de control"},
    ],
    "procedimientos": [
        {"code": "catalogo", "label": "Catálogo de procedimientos, pacientes y empleados"},
        {"code": "asignaciones", "label": "Asignación de personal a procedimientos"},
        {"code": "atenciones", "label": "Atenciones de procedimientos"},
    ],
    "referencias": [
        {"code": "pacientes", "label": "Búsqueda de pacientes y catálogos"},
        {"code": "admision_emergencia", "label": "Admisión de referidos desde emergencia"},
        {"code": "gestion", "label": "Gestión de referencias (resolución y contrarreferencia)"},
        {"code": "reportes", "label": "Exportación de reportes"},
    ],
    "salud_ambiental": [
        {"code": "defunciones", "label": "Certificados de defunción"},
    ],
    "seguimiento": [
        {"code": "pacientes", "label": "Listado y detalle de pacientes hospitalizados"},
        {"code": "notas_evolucion", "label": "Notas de evolución clínica"},
    ],
    "seguridad": [
        {"code": "resumen", "label": "Resumen de seguridad"},
        {"code": "roles", "label": "Catálogo de roles del sistema"},
        {"code": "empleados", "label": "Accesos de empleados"},
    ],
    "servicio_social": [
        {"code": "evaluaciones", "label": "Evaluaciones de servicio social"},
        {"code": "gestiones", "label": "Gestiones de seguimiento"},
    ],
    "sis": [
        {"code": "formato_fua", "label": "Formato FUA"},
        {"code": "afiliaciones", "label": "Afiliaciones SIS"},
    ],
    "telesalud": [
        {"code": "resumen", "label": "Resumen de teleconsultas y guía rápida MINSA"},
        {"code": "solicitudes", "label": "Solicitudes de teleconsulta (registro, programación, rechazo)"},
        {"code": "monitor", "label": "Monitor de teleconsultas del día"},
        {"code": "medicos", "label": "Médicos habilitados"},
    ],
}

def permiso_recurso(path, method, modulo, user=None):
    if modulo == "hospitalizacion":
        ruta = path.split("/hospitalizacion/", 1)[-1]
        if method == "GET" and (ruta == "panel-camas" or ruta.startswith("hospitalizaciones")):
            return "hospitalizacion.seguimiento"
        if ruta.startswith("hospitalizaciones/") and ruta.endswith("/notas"):
            return "hospitalizacion.seguimiento"
        return modulo
    if modulo != "consulta_externa":
        return modulo
    ruta = path.split("/consulta-externa/", 1)[-1]
    if ruta.startswith("programacion-medica"):
        if method == "GET" and user and user.get("role") == "enfermera":
            return "consulta_externa.triaje"
        return "consulta_externa.programacion" if method == "GET" else "consulta_externa.agendamiento"
    if ruta.startswith("citas"):
        if "confirmar" in ruta:
            return "consulta_externa.confirmacion"
        if method == "GET" and user and user.get("role") == "enfermera":
            return "consulta_externa.confirmacion"
        return "consulta_externa.atenciones" if method == "GET" else "consulta_externa.agendamiento"
    if ruta == "triaje/pendientes":
        if user and user.get("role") == "enfermera":
            return "consulta_externa.triaje"
        return "consulta_externa.atenciones" if method == "GET" else "consulta_externa.triaje"
    if ruta.startswith("triaje"):
        return "consulta_externa.atenciones" if method == "GET" and ruta != "triaje" else "consulta_externa.triaje"
    if ruta.startswith(("estado-citas-medico", "paciente-consulta", "atenciones-medicas", "farmacia", "laboratorio", "imagenologia", "hospitalizacion", "referencias")):
        return "consulta_externa.atenciones"
    if ruta.startswith("interconsultas") and "/programar/" not in ruta and ruta != "interconsultas/pendientes":
        return "consulta_externa.atenciones"
    return "consulta_externa"

async def contexto_hospital(db, usuario, hospital, habilitados):
    from app.sigarh.rrhh.models import Empleado
    from app.tenants.modulos.submodulos import modulo_padre
    perfil = None
    shared_id = getattr(usuario, 'perfil_usuario_id', None)
    if shared_id:
        from app.sigarh.mantenimiento.models import PerfilUsuario, RolSistema
        from app.sigarh.mantenimiento.security import lista
        from app.tenants.modulos.submodulos import permiso_incluye
        perfil_compartido = await db.scalar(select(PerfilUsuario).where(PerfilUsuario.id == shared_id,
            PerfilUsuario.tenant_id == hospital.id, PerfilUsuario.is_active.is_(True)))
        rol = await db.scalar(select(RolSistema).where(RolSistema.id == perfil_compartido.rol_sistema_id,
            RolSistema.tenant_id == hospital.id, RolSistema.panel == 'app', RolSistema.is_active.is_(True))) if perfil_compartido else None
        if not rol or rol.tipo_usuario != usuario.role:
            raise HTTPException(403, 'El perfil y rol hospitalarios deben estar activos y corresponder a la cuenta')
        concedidos = lista(rol.modulos_permitidos)
        pedidos = lista(perfil_compartido.modulos_acceso)
        effective = [c for c in set(concedidos + pedidos) if permiso_incluye(concedidos, c) and permiso_incluye(pedidos, c)]
        perfil = type('PerfilEfectivo', (), {'id': perfil_compartido.id, 'modulos': effective})()
        if rol.modulo_requerido and rol.modulo_requerido not in habilitados:
            raise HTTPException(403, 'El m?dulo requerido por el rol est? deshabilitado')
    elif usuario.perfil_hospital_id:
        perfil = await db.scalar(select(PerfilHospital).where(
            PerfilHospital.id == usuario.perfil_hospital_id,
            PerfilHospital.tenant_id == hospital.id, PerfilHospital.is_active.is_(True)))
        if not perfil or perfil.role != usuario.role:
            raise HTTPException(403, "El perfil hospitalario está inactivo o no corresponde al rol")
    elif usuario.role != "administrador":
        raise HTTPException(403, "Asigne un perfil hospitalario a esta cuenta desde SIGARH > Mantenimiento > Usuarios")
    empleado = None
    if usuario.empleado_id:
        empleado = await db.scalar(select(Empleado).where(Empleado.id == usuario.empleado_id,
            Empleado.tenant_id == hospital.id, Empleado.is_active.is_(True)))
        if not empleado:
            raise HTTPException(403, "El empleado vinculado está inactivo o pertenece a otro hospital")
    if usuario.role == "enfermera" and not empleado:
        raise HTTPException(403, "Vincule la cuenta de enfermería a un empleado del hospital")
    if usuario.role == "medico" and not empleado:
        raise HTTPException(403, "Vincule la cuenta médica a un empleado del hospital")
    if shared_id:
        grupos = set(lista(rol.grupos_ocupacionales_permitidos))
        if grupos and (not empleado or str(empleado.grupo_ocupacional_id) not in grupos):
            raise HTTPException(403, 'El grupo ocupacional no est? autorizado por el rol')
    # medico/enfermera ya no se recortan contra un allowlist fijo en código:
    # su alcance real lo define el perfil configurado en SIGARH (arriba),
    # igual que para cualquier otro rol hospitalario.
    permisos = set(perfil.modulos) if perfil else set(habilitados)
    permisos = sorted(c for c in permisos if modulo_padre(c) in habilitados)
    return {"sub": str(usuario.id), "name": usuario.name, "email": usuario.email,
        "role": usuario.role, "panel": usuario.panel, "tenant_id": str(hospital.id),
        "active_modules": permisos, "perfil_id": str(shared_id) if shared_id else None, "perfil_hospital_id": str(perfil.id) if perfil else None,
        "empleado_id": str(empleado.id) if empleado else None, "session_version": usuario.session_version}

async def validar_perfil(db, tid, perfil_id, role, empleado_id, panel):
    if panel != "app":
        if perfil_id:
            raise HTTPException(400, "El perfil hospitalario solo corresponde al panel hospitalario")
        return
    if not perfil_id:
        if role != "administrador":
            raise HTTPException(400, "Seleccione un perfil hospitalario para este usuario")
        return
    perfil = await db.scalar(select(PerfilHospital).where(PerfilHospital.id == perfil_id,
        PerfilHospital.is_active.is_(True)))
    if not perfil or (tid and perfil.tenant_id != tid) or perfil.role != role:
        raise HTTPException(400, "Seleccione un perfil activo del hospital que corresponda al rol")
    if role == "medico":
        from app.sigarh.rrhh.models import Empleado
        from app.sigarh.mantenimiento.models import Profesion
        empleado = await db.get(Empleado, empleado_id) if empleado_id else None
        profesion = await db.get(Profesion, empleado.profesion_id) if empleado and empleado.profesion_id else None
        if not empleado or not profesion or profesion.codigo != "MED":
            raise HTTPException(400, "La cuenta médica debe vincularse a un empleado con profesión Médico Cirujano")

    if role == "enfermera":
        from app.sigarh.rrhh.models import Empleado
        from app.sigarh.mantenimiento.models import Profesion
        empleado = await db.get(Empleado, empleado_id) if empleado_id else None
        profesion = await db.get(Profesion, empleado.profesion_id) if empleado and empleado.profesion_id else None
        if not empleado or not profesion or profesion.codigo != "ENF":
            raise HTTPException(400, "La cuenta de enfermería debe vincularse a un empleado con profesión Enfermería")

async def verificar_ambito_medico(request, user):
    """Impide abrir citas/agendas ajenas, incluso con un UUID conocido."""
    if user.get("role") != "medico":
        return
    from app.core.tenant_db import get_tenant_by_id, get_tenant_sessionmaker
    from app.hospital.consulta_externa.models import Cita, ProgramacionMedica
    tid = uuid.UUID(user["tenant_id"])
    empleado_id = uuid.UUID(user["empleado_id"])
    hospital = await get_tenant_by_id(tid)
    async with get_tenant_sessionmaker(hospital.database_name)() as db:
        cid = request.path_params.get("cita_id")
        pid = request.path_params.get("prog_id") or request.path_params.get("programacion_id")
        try:
            if cid:
                cita = await db.scalar(select(Cita).where(Cita.id == uuid.UUID(str(cid)), Cita.tenant_id == tid))
                pid = cita.programacion_medica_id if cita else None
                if not pid:
                    raise HTTPException(404, "Cita no encontrada")
            if pid:
                prog = await db.scalar(select(ProgramacionMedica).where(ProgramacionMedica.id == uuid.UUID(str(pid)),
                    ProgramacionMedica.tenant_id == tid, ProgramacionMedica.medico_id == empleado_id))
                if not prog:
                    raise HTTPException(404, "Programación no encontrada")
        except ValueError:
            raise HTTPException(422, "Identificador inválido")
