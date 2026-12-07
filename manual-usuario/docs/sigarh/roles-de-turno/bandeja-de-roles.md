# Bandeja de Roles

Bandeja de los roles de turno enviados a revisión (estado **Pendiente**). Desde aquí la jefatura revisa cada rol y lo aprueba o rechaza.

**Ruta de menú:** Portal SIGARH › Roles Pendientes › Bandeja de Roles
**Permiso necesario:** submódulo *Bandeja de Roles* del módulo *Roles Pendientes* habilitado en su perfil. Para **aprobar o rechazar** además se necesita el permiso de acción **Aprobar roles de turno**; si su rol del sistema no tiene **Alcance global**, solo puede decidir roles del servicio del que usted es jefe (casilla **Jefe de este servicio** en su ficha de [Empleados](../recursos-humanos/empleados.md)).

## Vista general de la pantalla

La pantalla **Roles Pendientes** («Bandeja de roles enviados a revisión») tiene:

- **Filtros**: categoría (**Todas las categorías**), modalidad (**Todas las modalidades**, se habilita al elegir una categoría), **Año** y **Mes**.
- **Contador**: «N pendientes».
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Modalidad** | Categoría de personal y tipo de rol (por ejemplo, «Técnicos y Auxiliares · Rol de Retén»). |
| **Servicio** | Servicio del rol. |
| **Departamento** | Departamento del servicio. |
| **Período** | Mes y año. |
| **Personal** | Número de empleados. |
| **Enviado por** | Usuario que elaboró el rol. |
| **Acciones** | Icono del ojo (**Revisar**). |

- En la cabecera, el botón **Solicitudes de Modificación** abre [Solicitudes de Modificacion](solicitudes-de-modificacion.md).

Si no hay roles, verá «No hay roles pendientes de revisión».

## Revisar un rol

1. Haga clic en el icono del ojo (**Revisar**). Se abre la pantalla **Revisar rol** con el nombre del servicio.
2. Lea el resultado del diagnóstico, que aparece arriba:
    - En rojo: «No se puede aprobar: N problema(s) que impiden generar cupos», con la lista de problemas.
    - En ámbar: las advertencias, que solo informan.
    - En verde: «El rol está listo: todas las actividades asistenciales generarán cupos.».
3. Revise el detalle del rol:
    - Datos generales: **Modalidad**, **Departamento**, **Servicio**, **Período**, **Personal**, **Actividades** y **Turnos**.
    - **Creado por**, **Enviado** (fecha y hora), y si ya hubo revisión, **Revisado por** y **Fecha revisión**.
    - Si falta algo: «Programación incompleta: falta actividad o turno en algún empleado.».
    - Cada empleado con su DNI, sus actividades (con la etiqueta **Requiere consultorio** cuando corresponde) y sus turnos (horario, horas y días).
    - Si el rol incluye guardias, una sección plegable **Guardias programadas: S/ ...** con la estimación de su valor, cuántas están pendientes de revisión y una tabla por empleado y fecha (**Empleado / fecha**, **Horario**, **Estimación** con su **Sustento**, **Asistencia / revisión**).

## Aprobar un rol

1. En la pantalla **Revisar rol**, haga clic en **Aprobar**. El botón está deshabilitado si el diagnóstico tiene problemas.
2. Confirme «¿Aprobar este rol? Se sincronizará la programación médica de App Hospitalario.».

Al aprobar:

- El rol pasa a **Aprobado** y se ve en [Roles Aprobados](roles-aprobados.md).
- El sistema sincroniza la programación médica del mes en el Portal Hospital.
- Se genera una notificación. Si alguna cita de Consulta Externa queda sin médico de respaldo, se genera una alerta «N cita(s) requieren reprogramación».

## Rechazar un rol

1. Haga clic en **Rechazar**. Aparece el campo **Motivo del rechazo**.
2. Escriba qué debe corregirse (mínimo 5 caracteres).
3. Haga clic en **Confirmar rechazo** (o en **Cancelar** para desistir).

El rol pasa a **Rechazado** y vuelve a [Creación de Roles](creacion-de-roles.md), donde el elaborador ve el motivo, lo corrige y lo reenvía. Se genera una notificación.

## Validaciones y mensajes frecuentes

- «Corrige los errores del diagnóstico antes de aprobar.» / «No se puede aprobar el rol: ...» — el rol tiene problemas; rechácelo indicando qué corregir.
- «Quien elaboró el rol no puede aprobarlo; debe revisarlo otra persona.» — pida a otra persona con permiso que lo revise.
- «No tiene permiso para aprobar roles de turno de este servicio.» / «No tiene permiso para revisar roles de turno de este servicio.» — su perfil no tiene el permiso o usted no es jefe de ese servicio.
- «El rol antiguo requiere identificar a su elaborador antes de aprobarse.» — el rol no tiene registrado quién lo elaboró; consulte con el administrador.
- «El motivo del rechazo es obligatorio» — escriba al menos 5 caracteres.
- «Solo se pueden aprobar roles en estado pendiente.» / «Solo se pueden rechazar roles en estado pendiente.» — el rol ya fue decidido.
