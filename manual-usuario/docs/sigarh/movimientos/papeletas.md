# Papeletas

Trámite de salida de un trabajador durante su jornada (papeleta de salida). Tiene dos opciones de menú: **Tramitar Papeleta** para registrar la salida y **Estado de Papeletas** para autorizarla y registrar el retorno.

**Ruta de menú:** Portal SIGARH › Movimientos › Papeletas › Tramitar Papeleta / Estado de Papeletas
**Permiso necesario:** submódulo *Tramitar Papeleta* para registrar; submódulo *Estado de Papeletas* para autorizar, rechazar y registrar el retorno.

## Tramitar una papeleta

La pantalla **Tramitar Papeleta** («Solicitud de salida del trabajador durante la jornada») tiene una sección, **Solicitud de Salida**.

1. Escriba el **DNI del trabajador** y salga del campo. El campo **Trabajador** muestra su nombre.
2. Complete los demás datos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Motivo** | Sí | Asuntos particulares, Comisión, Salud, Trámite personal u Otro. |
| **N° de documento** | No | Hasta 50 caracteres. |
| **Documento sustentatorio (URL)** | Solo si el motivo es Salud | Enlace al documento. Es obligatorio cuando el motivo es **Salud**. |
| **Detalle** | No | Hasta 500 caracteres. |

3. Haga clic en **Tramitar**. El sistema lo lleva a **Estado de Papeletas**, donde la papeleta aparece como **Pendiente**.

Reglas que aplica el sistema:

- La fecha de trámite es la de hoy y no se edita.
- El trabajador no puede tener otra papeleta pendiente o aprobada el mismo día.
- La hora de salida se registra al aprobar; la de retorno, al usar **Registrar retorno**.

## Estado de Papeletas

La pantalla **Estado de Papeletas** («Autoriza la salida y registra el retorno del personal») tiene:

- **Tarjetas de resumen** (filtradas por la fecha elegida, si la hay): **Total**, **Por autorizar**, **Fuera (sin retorno)** y **Aprobadas**.
- **Filtros**: **Todas**, **Pendientes**, **Aprobadas**, **Rechazadas** y un campo de fecha.
- **Tabla** con las columnas **Fecha**, **Trabajador**, **Motivo**, **Doc.** (enlace al documento, si existe), **Estado**, **Salida**, **Retorno** y **Acciones**.
- El botón **Tramitar** en la cabecera.
- Al pie, «Mostrando X de Y papeletas» y **Cargar más** cuando hay más resultados.

### Autorizar la salida

1. Ubique la papeleta **Pendiente**.
2. Haga clic en el icono **Aprobar**. El sistema registra la hora actual como hora de **Salida**.

### Registrar el retorno

1. Ubique la papeleta **Aprobada** que aún no tiene retorno (también se cuentan en la tarjeta **Fuera (sin retorno)**).
2. Haga clic en el icono de la flecha de regreso (**Registrar retorno**). El sistema registra la hora actual como hora de **Retorno**.

### Rechazar una papeleta

1. Haga clic en el icono **Rechazar**.
2. En la ventana **Rechazar papeleta**, escriba el motivo («Motivo del rechazo (requerido)»).
3. Haga clic en **Rechazar** (o en **Cancelar**).

Cada aprobación o rechazo genera una notificación en SIGARH.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | Solicitud registrada, aún sin autorizar. | Aprobar o rechazar. |
| **Aprobado** | Salida autorizada; tiene hora de salida. | Registrar retorno (una sola vez). |
| **Rechazado** | Salida no autorizada. | Solo consultar. |

## Validaciones y mensajes frecuentes

- «Busca y selecciona un empleado por DNI» — cargue al trabajador por su DNI.
- «El empleado está inactivo» / «El empleado no existe o no está activo» — solo se aceptan empleados activos.
- «El motivo es requerido» — elija un motivo.
- «Para el motivo Salud es obligatorio adjuntar el documento» — complete **Documento sustentatorio (URL)**.
- «El empleado ya tiene una papeleta pendiente o aprobada para ese día» — no se puede registrar una segunda papeleta el mismo día.
- «La papeleta ya fue ...» — ya tiene una decisión.
- «Solo se puede registrar el retorno de una papeleta aprobada» / «El retorno ya fue registrado» — revise el estado de la papeleta.
