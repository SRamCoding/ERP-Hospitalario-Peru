# Justificacion y Vacaciones

Bandeja para registrar y revisar dos tipos de solicitud: **Justificación / Inasistencia** y **Solicitud de Vacaciones**. Desde aquí se aprueban o rechazan.

**Ruta de menú:** Portal SIGARH › Movimientos › Justificacion y Vacaciones
**Permiso necesario:** submódulo *Justificacion y Vacaciones* del módulo *Movimientos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Justificación y Vacaciones** («Bandeja de revisión: aprueba o rechaza licencias y justificaciones») tiene:

- **Tarjetas de resumen**: **Total**, **Por revisar**, **Aprobadas** y **Días aprobados**. Se calculan sobre todas las solicitudes (filtradas por motivo, si eligió uno). Si no pueden cargarse, verá «Resumen no disponible» con el enlace **Reintentar**.
- **Filtros**: **Todas**, **Pendientes**, **Aprobadas**, **Rechazadas** y un selector de motivo (**Todos los motivos**).
- **Tabla** con las columnas **DNI**, **Empleado**, **Tipo** (justificación o vacación), **Motivo**, **Inicio – Fin**, **Días**, **Estado** y **Acciones**.
- Al pie, «Mostrando X de Y solicitudes» y el botón **Cargar más** cuando hay más resultados.
- El botón **Nueva solicitud** en la cabecera.

En la columna **Acciones**:

- El icono del ojo (**Ver detalle**) abre una ventana con DNI, tipo, motivo, fecha de **Trámite**, **Período** y días, **Detalle**, **Motivo de rechazo** (si lo hay) y el enlace **Ver documento** (si se adjuntó). Se cierra con **Cerrar**.
- Si la solicitud está pendiente, aparecen además el icono de visto (**Aprobar**) y el icono de aspa (**Rechazar**).

## Registrar una solicitud

1. Haga clic en **Nueva solicitud**.
2. En **Trabajador y Tipo**:
    1. Elija el **Tipo de movimiento**: **Justificación / Inasistencia** o **Solicitud de Vacaciones**.
    2. Escriba el **DNI del empleado** (8 dígitos) y salga del campo. El sistema busca al trabajador y muestra su nombre en **Empleado**.
3. En **Datos de la Solicitud**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Motivo** | No | Motivo del catálogo de [Motivos de Justificacion](../recursos-humanos/motivos-de-justificacion.md), o **Sin motivo específico**. |
| **N° de documento** | No | Hasta 50 caracteres. |
| **Fecha de trámite** | No | Por defecto, hoy. |
| **Días** | — | Se calcula solo (incluye inicio y fin). |
| **Fecha inicio** | Sí | Primer día. |
| **Fecha fin** | Sí | Último día. No puede ser anterior a la fecha de inicio. |
| **Documento sustentatorio (URL)** | No | Enlace al documento de sustento. |
| **Detalle** | No | Hasta 500 caracteres. |

4. Haga clic en **Registrar**. La solicitud queda **Pendiente** en esta misma bandeja.

!!! note "Nota"
    La pantalla indica que el módulo de saldo vacacional aún no está implementado: el sistema no controla cuántos días de vacaciones le quedan al trabajador.

## Aprobar una solicitud

1. Ubique la solicitud pendiente (puede usar el filtro **Pendientes**).
2. Haga clic en el icono **Aprobar**.

Al aprobar, la asistencia del trabajador en cada día del período queda marcada como **Justificado** (si no existía registro de asistencia para algún día, el sistema lo crea).

## Rechazar una solicitud

1. Haga clic en el icono **Rechazar**.
2. En la ventana **Rechazar solicitud**, escriba el motivo («Motivo del rechazo (requerido)»).
3. Haga clic en **Rechazar**. Para desistir, haga clic en **Cancelar**.

## Revisar o editar una solicitud desde su ficha

También puede abrir una solicitud desde los accesos del inicio de SIGARH. En su ficha verá:

- **Resolución**: el **Estado actual**, quién la revisó y, si está pendiente, el campo **Motivo del rechazo** y los botones **Aprobar** y **Rechazar**.
- **Datos de la Solicitud**: **Tipo**, **Motivo**, **N° de documento**, **Fecha de trámite**, **Fecha inicio**, **Fecha fin**, **Documento sustentatorio (URL)** y **Detalle**, con el botón **Guardar Cambios**. Solo se pueden guardar cambios mientras la solicitud esté pendiente.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | En espera de revisión. | Ver detalle, aprobar, rechazar, editar. |
| **Aprobado** | Aceptada; la asistencia del período quedó como Justificado. | Ver detalle. |
| **Rechazado** | No aceptada; se guarda el motivo. | Ver detalle. |

## Validaciones y mensajes frecuentes

- «Busca y selecciona un empleado por DNI» — escriba el DNI y salga del campo para que se cargue el trabajador.
- «No se encontró un empleado con DNI ...» — el DNI no está registrado en [Empleados](../recursos-humanos/empleados.md).
- «El empleado está inactivo» — no se pueden registrar trámites para empleados inactivos.
- «Las fechas son requeridas» — complete las dos fechas.
- «La fecha de fin no puede ser anterior a la de inicio» — corrija el período.
- «Indica el motivo del rechazo» — escriba el motivo antes de rechazar.
- «La solicitud ya fue ..., no puede volver a decidirse» — otra persona ya la decidió.
