# Justificaciones e Inasistencias

Registro y revisión de las justificaciones de ausencias y permisos del personal. Al aprobar una justificación, la asistencia del trabajador en los días que cubre queda marcada automáticamente como **Justificado**.

**Ruta de menú:** Portal SIGARH › Recursos Humanos › Justificaciones e Inasistencias
**Permiso necesario:** submódulo *Justificaciones e Inasistencias* del módulo *Recursos Humanos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Justificaciones e Inasistencias** («Consulta y gestión de justificaciones de ausencias y permisos») tiene:

- **Tarjetas de resumen**: **Total**, **Pendientes**, **Aprobadas** y **Días justificados**. Total cuenta todas las que cumplen el filtro; las otras tres se calculan sobre las filas ya cargadas en pantalla.
- **Filtros**: empleado (**Todos los empleados**), motivo (**Todos los motivos**), estado (**Todos los estados**, Pendiente, Aprobado, Rechazado), **Desde** y **Hasta**.
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **DNI** | DNI del trabajador. |
| **Trabajador** | Nombre completo. |
| **Régimen** | Régimen laboral registrado en la ficha. |
| **Cargo** | Cargo laboral. |
| **Motivo** | Motivo de justificación. |
| **Inicio – Fin** | Período que cubre. |
| **Días** | Número de días (incluye la fecha de inicio y la de fin). |
| **Documento** | N° de documento. |
| **Estado** | Pendiente, Aprobado o Rechazado. |
| **Acc.** | Icono del lápiz (**Editar**) e icono de la papelera (**Eliminar**). |

- Al pie: «Mostrando X de Y justificaciones» y, si hay más, el botón **Cargar más** (carga 50 más cada vez).
- El botón **Nueva Justificación** en la cabecera.

!!! note "Nota"
    La tabla también puede listar solicitudes registradas desde **Movimientos** (vacaciones y licencias), porque comparten el mismo registro. Esas solicitudes se abren, aprueban o rechazan en sus propias bandejas: [Justificacion y Vacaciones](../movimientos/justificacion-y-vacaciones.md) y [Estado Licencia](../movimientos/estado-licencia.md). Desde esta pantalla solo se pueden abrir y decidir las justificaciones propiamente dichas.

## Registrar una justificación

1. Haga clic en **Nueva Justificación**. Se abre **Crear Justificación**.
2. En **Trabajador y Motivo**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Empleado** | Sí | Trabajador que se ausentó. |
| **Motivo** | No | Motivo del catálogo (solo activos). Puede dejar **Sin motivo específico**, aunque se recomienda elegir uno para los reportes de ausentismo. |
| **N° de documento** | No | Hasta 50 caracteres. Ej.: MEMO-0123-2026. |
| **Fecha de trámite** | No | Por defecto, hoy. |

3. En **Período y Estado**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Fecha inicio** | Sí | Primer día que cubre. |
| **Fecha fin** | Sí | Último día que cubre. No puede ser anterior a la fecha de inicio. |
| **Días** | — | Se calcula solo (ambos extremos incluidos). |
| **Estado** | — | Selector visible en el formulario. |
| **Descripción / Sustento** | No | Detalle del permiso o ausencia. |

4. Haga clic en **Crear**.

!!! warning "Importante"
    Aunque el formulario muestra un selector de **Estado**, toda justificación nueva se guarda como **Pendiente**. Para aprobarla o rechazarla, ábrala con el icono del lápiz y use la sección **Resolución**.

## Aprobar o rechazar una justificación

1. En la lista, haga clic en el icono del lápiz de la justificación.
2. En la sección **Resolución** verá el **Estado actual** y, si ya fue revisada, el nombre de quien la revisó.
3. Para **aprobar**: haga clic en **Aprobar**. La asistencia de cada día del período se marca como **Justificado** (si no existía registro de asistencia para algún día, el sistema lo crea).
4. Para **rechazar**: escriba el **Motivo del rechazo** (requerido, hasta 500 caracteres) y haga clic en **Rechazar**.

Al decidir, el sistema genera una notificación en SIGARH. Una justificación ya aprobada o rechazada no puede volver a decidirse.

## Editar una justificación

Mientras la justificación esté **Pendiente**:

1. Ábrala con el icono del lápiz.
2. En **Datos de la Justificación** cambie **Motivo**, **N° de documento**, **Fecha de trámite**, **Fecha inicio**, **Fecha fin** o **Descripción / Sustento**. Los **Días** se recalculan.
3. Haga clic en **Guardar Cambios**.

El trabajador no se puede cambiar. Una justificación aprobada o rechazada ya no se puede editar.

## Eliminar una justificación

Haga clic en el icono de la papelera y confirme «Eliminar esta justificación?». Solo se pueden eliminar justificaciones **Pendientes**; las ya decididas se conservan como historial.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | Registrada, a la espera de revisión. | Editar, aprobar, rechazar o eliminar. |
| **Aprobado** | Aceptada. La asistencia del período quedó como Justificado. | Solo consultar. |
| **Rechazado** | No aceptada; se guarda el motivo del rechazo. | Solo consultar. |

!!! tip "Consejo"
    Registre el N° de documento del memo o solicitud física: es la trazabilidad ante auditoría. Antes de aprobar, verifique que el documento y el sustento estén completos.

## Validaciones y mensajes frecuentes

- «El empleado es requerido» — elija el trabajador.
- «Las fechas de inicio y fin son requeridas» / «Las fechas son requeridas» — complete ambas fechas.
- «La fecha de fin no puede ser anterior a la de inicio» — corrija el período.
- «Indica el motivo del rechazo» — escriba el motivo antes de rechazar.
- «La solicitud ya fue aprobado, no puede volver a decidirse» (o «rechazado») — ya tiene una decisión.
- «La solicitud ya fue ...; no se puede editar» / «...; no se puede eliminar» — solo se modifican o eliminan solicitudes pendientes.
- «El N° de documento no debe superar 50 caracteres» — acorte el número.
