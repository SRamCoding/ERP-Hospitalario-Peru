# Cambio de Turno

Trámite para que dos trabajadores intercambien turnos: el **solicitante** deja de trabajar en su fecha original y el **aceptante** lo cubre; a cambio, el solicitante trabaja en la fecha de reemplazo. Tiene dos opciones de menú: **Tramitar Cambio de Turno** y **Estado Cambio Turno**.

**Ruta de menú:** Portal SIGARH › Movimientos › Cambio de Turno › Tramitar Cambio de Turno / Estado Cambio Turno
**Permiso necesario:** submódulo *Tramitar Cambio de Turno* para registrar; submódulo *Estado Cambio Turno* para consultar, aprobar y rechazar.

## Tramitar un cambio de turno

La pantalla **Tramitar Cambio de Turno** («Solicitud entre dos trabajadores y dos fechas») tiene tres secciones.

1. En **Identificación**:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Servicio** | Sí | Servicio en el que se realiza el cambio. |
| **N° de documento** | No | Hasta 50 caracteres. |

2. En **Solicitante** («Quien pide el cambio y su fecha original»):
    1. Escriba el **DNI del solicitante** y salga del campo. El campo **Empleado** muestra su nombre y modalidad.
    2. Elija la **Fecha original** (obligatoria): el día que el solicitante deja de trabajar.
3. En **Aceptante** («Quien cubre el turno y su fecha de reemplazo»):
    1. Escriba el **DNI del aceptante** y salga del campo.
    2. Elija la **Fecha de reemplazo** (obligatoria).
4. Revise el resumen del panel lateral (solicitante, fecha original, aceptante, fecha de reemplazo).
5. Haga clic en **Tramitar**. El sistema lo lleva a **Estado Cambio Turno**, donde la solicitud aparece como **Pendiente**.

Reglas que aplica el sistema:

- Solicitante y aceptante deben ser personas distintas y estar activas.
- La fecha original y la de reemplazo deben ser diferentes.
- La fecha original no puede ser una fecha pasada.
- No puede existir otro cambio pendiente o aprobado del mismo solicitante para esa fecha.

## Revisar cambios de turno (Estado Cambio Turno)

La pantalla **Estado de Cambios de Turno** («Revisa y decide las solicitudes de intercambio») tiene:

- **Tarjetas de resumen**: **Total**, **Pendientes**, **Aprobados** y **Rechazados**.
- **Filtros**: **Todos**, **Pendientes**, **Aprobados**, **Rechazados**.
- **Tabla** con las columnas **Documento**, **Solicitud** (fecha de registro), **Solicitante**, **Aceptante**, **F. original**, **F. reemplazo**, **Estado** y **Acciones**.
- El botón **Tramitar** en la cabecera.
- Al pie, «Mostrando X de Y solicitudes» y **Cargar más** cuando hay más resultados.

En **Acciones**, las solicitudes pendientes muestran los iconos **Aprobar** y **Rechazar**; las ya decididas muestran «por» y el nombre de quien las revisó.

### Aprobar un cambio de turno

1. Haga clic en el icono **Aprobar** de la solicitud.

Al aprobar:

- La asistencia del solicitante en la fecha original y la del aceptante en la fecha de reemplazo quedan como **Justificado**, con la observación de quién cubrió el turno.
- Si el solicitante tenía programación médica activa ese día, esa agenda pasa al aceptante. Para ello, el aceptante debe pertenecer al mismo servicio de la agenda; si no, el sistema no aprueba el cambio.
- Se genera una notificación en SIGARH.

### Rechazar un cambio de turno

1. Haga clic en el icono **Rechazar**.
2. En la ventana **Rechazar cambio de turno**, escriba el motivo («Motivo del rechazo (requerido)»).
3. Haga clic en **Rechazar** (o en **Cancelar** para desistir).

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | En espera de revisión. | Aprobar o rechazar. |
| **Aprobado** | El intercambio se aplicó en la asistencia (y en la agenda, si correspondía). | Solo consultar. |
| **Rechazado** | No se aplicó. | Solo consultar. |

## Validaciones y mensajes frecuentes

- «El servicio es requerido» — elija el servicio.
- «Busca al solicitante y al aceptante por DNI» — cargue a ambos trabajadores.
- «Deben ser personas distintas» / «El solicitante y el aceptante deben ser personas distintas» — use dos trabajadores diferentes.
- «Ambas fechas son requeridas» — complete las dos fechas.
- «Las fechas deben ser diferentes» — la fecha original y la de reemplazo no pueden coincidir.
- «La fecha original no puede ser una fecha pasada» — elija hoy o una fecha posterior.
- «El empleado está inactivo» / «El solicitante no existe o no está activo» / «El aceptante no existe o no está activo» — solo se aceptan empleados activos.
- «Ya existe un cambio de turno pendiente o aprobado para ese solicitante y esa fecha» — revise la solicitud existente.
- «El aceptante no pertenece al servicio de la agenda que cubriría ese día; no se puede reasignar automáticamente la programación médica.» — el aceptante debe ser del mismo servicio que la agenda del solicitante.
- «El cambio de turno ya fue ...» — ya tiene una decisión.
