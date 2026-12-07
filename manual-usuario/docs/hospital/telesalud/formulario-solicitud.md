# Formulario Solicitud

En esta pantalla se registran las solicitudes de teleconsulta de los pacientes y se resuelven: se programan enlazándolas con una cita virtual o se rechazan indicando el motivo.

**Ruta de menú:** Portal Hospital › TeleSalud › Formulario Solicitud
**Permiso necesario:** módulo *Telesalud* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Formulario de Solicitud**. En la cabecera está el botón **Nueva solicitud**.

**Filtro por estado:** botones **Todas**, **pendiente**, **programada** y **rechazada**. El botón activo queda resaltado.

**Tabla de solicitudes** (encima se indica la cantidad, por ejemplo "8 solicitudes"):

| Columna | Qué muestra |
|---|---|
| **Paciente** | Nombre del paciente y, entre paréntesis, su DNI. |
| **Motivo** | Motivo de la solicitud. |
| **Medio** | Medio preferido: LLAMADA, WHATSAPP o VIDEOLLAMADA. |
| **Estado** | **pendiente**, **programada** o **rechazada**. En las rechazadas se muestra debajo el motivo del rechazo. |
| **Fecha** | Fecha y hora de registro de la solicitud. |
| (sin título) | En las solicitudes pendientes: casilla "ID de cita virtual" y botones **Programar** y **Rechazar**. |

Si no hay solicitudes, aparece "No hay solicitudes registradas todavía."

## Registrar una solicitud

1. Haga clic en **Nueva solicitud**. Se abre el formulario **Nueva solicitud de teleconsulta**.
2. Complete los campos.
3. Haga clic en **Registrar solicitud**.
4. El sistema muestra "Solicitud registrada." y la solicitud aparece con estado **pendiente**.

Para cerrar el formulario sin guardar, haga clic en **Cerrar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **DNI o ID del paciente** | Sí | Identificador del paciente registrado en el hospital (vea la advertencia más abajo). |
| **Medio preferido** | Sí | **Llamada** (valor inicial), **WhatsApp** o **Videollamada**. |
| **Motivo** | Sí | Por qué el paciente solicita la teleconsulta. |
| **Contacto (opcional, si es distinto al registrado)** | No | Teléfono o correo, solo si es distinto al que figura en los datos del paciente. |

!!! warning "Importante"
    Aunque la etiqueta dice "DNI o ID del paciente", el sistema solo acepta el identificador interno del paciente, no el número de DNI. Si escribe el DNI, la solicitud no se registra. Consulte con el administrador del sistema cómo obtener ese identificador.

## Programar una solicitud

Antes de programar, la cita debe existir:

1. Cree la cita del paciente en Consulta Externa, sobre una programación médica con modalidad **VIRTUAL** (vea [Agendamiento](../admision/agendamiento.md)).
2. En la fila de la solicitud **pendiente**, escriba el identificador de esa cita en la casilla "ID de cita virtual".
3. Haga clic en **Programar** (el botón se activa cuando la casilla tiene un valor).
4. El sistema muestra "Solicitud programada." y el estado cambia a **programada**.

Debajo de la tabla se recuerda: "Para programar, cree primero la cita en Consulta Externa sobre una programación con modalidad VIRTUAL y pegue aquí su ID."

## Rechazar una solicitud

1. En la fila de la solicitud **pendiente**, haga clic en **Rechazar**.
2. En la ventana "Motivo del rechazo:", escriba el motivo.
3. Haga clic en **Aceptar**. Si hace clic en **Cancelar** o deja el motivo vacío, no se rechaza.
4. El sistema muestra "Solicitud rechazada." y el estado cambia a **rechazada**, con el motivo visible en la tabla.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **pendiente** | Solicitud registrada, aún sin resolver. | **Programar** o **Rechazar**. |
| **programada** | La solicitud está enlazada a una cita virtual. | Solo consulta. |
| **rechazada** | La solicitud no procede; se muestra el motivo. | Solo consulta. |

## Validaciones y mensajes frecuentes

- "Paciente no encontrado" — El identificador del paciente no corresponde a ningún paciente del hospital.
- "Cita no encontrada" — El identificador de la cita no existe. Verifíquelo en Consulta Externa.
- "La cita pertenece a otro paciente" — La cita indicada es de un paciente distinto al de la solicitud.
- "La cita debe pertenecer a una programación con modalidad VIRTUAL" — La cita es presencial. Cree la cita en una programación virtual.
- "Esa cita ya está enlazada a otra solicitud" — Cada cita solo puede usarse para una solicitud.
- "La solicitud ya está en estado '…'" — Otra persona ya programó o rechazó la solicitud. Actualice la pantalla.
- "Solicitud no encontrada" — La solicitud ya no está disponible.
