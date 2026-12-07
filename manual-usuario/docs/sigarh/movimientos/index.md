# Movimientos

El módulo **Movimientos** de SIGARH reúne los trámites de personal que alteran la asistencia programada: justificaciones e inasistencias, vacaciones, licencias, cambios de turno entre trabajadores y papeletas de salida durante la jornada. Cada trámite se registra, queda **Pendiente** y luego se aprueba o rechaza.

**Ruta de menú:** Portal SIGARH › Movimientos
**Permiso necesario:** módulo *Movimientos* habilitado en su perfil. Cada opción del menú (por ejemplo, *Tramitar Licencia* o *Estado Licencia*) puede concederse por separado, de modo que una persona puede tramitar y otra revisar.

## ¿Quién lo usa?

- **Personal de Recursos Humanos o de las jefaturas** que registra los trámites a pedido del trabajador.
- **Responsables de la revisión** (jefaturas, RR. HH.) que aprueban o rechazan las solicitudes desde las pantallas de estado.

## Submódulos

| Opción de menú | Para qué sirve |
|---|---|
| [Justificacion y Vacaciones](justificacion-y-vacaciones.md) | Registrar y revisar justificaciones de inasistencia y solicitudes de vacaciones. |
| [Tramitar Licencia](tramitar-licencia.md) | Registrar la solicitud de licencia de un trabajador. |
| [Estado Licencia](estado-licencia.md) | Consultar, aprobar o rechazar las licencias tramitadas. |
| [Cambio de Turno](cambio-de-turno.md) › **Tramitar Cambio de Turno** / **Estado Cambio Turno** | Registrar y revisar intercambios de turno entre dos trabajadores. |
| [Papeletas](papeletas.md) › **Tramitar Papeleta** / **Estado de Papeletas** | Registrar salidas durante la jornada, autorizarlas y registrar el retorno. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Tramitar la solicitud<br/>buscando al trabajador por DNI] --> B[Pendiente]
    B -- Aprobar --> C[Aprobado]
    B -- Rechazar con motivo --> D[Rechazado]
    C --> E[Se actualiza la asistencia<br/>o se registra la salida]
```

1. El trámite se registra buscando al trabajador por su **DNI** en el registro de [Empleados](../recursos-humanos/empleados.md). Solo se aceptan empleados activos.
2. La solicitud queda en estado **Pendiente**.
3. Quien tiene acceso a la pantalla de estado o bandeja la revisa y hace clic en **Aprobar** o **Rechazar** (el rechazo exige escribir un motivo).
4. Al aprobar:
    - Justificaciones, vacaciones y licencias: la asistencia de cada día del período queda como **Justificado**.
    - Cambios de turno: la asistencia del solicitante en la fecha original y la del aceptante en la fecha de reemplazo queda como **Justificado**; además, la agenda médica del solicitante de ese día pasa al aceptante cuando corresponde.
    - Papeletas: se registra la hora de salida; luego se registra el retorno.
5. Cada decisión genera una notificación en SIGARH.

!!! note "Nota"
    Una solicitud ya aprobada o rechazada no puede volver a decidirse.
