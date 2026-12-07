# Roles de Turno

Los roles de turno son la programación mensual del personal de un servicio: quiénes trabajan, en qué actividades y en qué horarios y días. En SIGARH se elaboran en **Creacion de Roles**, se revisan en **Roles Pendientes** y quedan vigentes en **Roles Aprobados**. Al aprobarse un rol, el sistema sincroniza la programación médica que usa el Portal Hospital (por ejemplo, para los cupos de Consulta Externa).

**Ruta de menú:** Portal SIGARH › Creacion de Roles / Roles Pendientes / Roles Aprobados
**Permiso necesario:** cada grupo del menú se habilita por separado en su perfil. En **Creacion de Roles**, además, cada categoría de personal es un permiso propio: solo verá las categorías que su perfil tenga concedidas.

## ¿Quién lo usa?

- **Elaboradores de roles** (por ejemplo, coordinación del servicio o RR. HH.): crean el rol, agregan personal, actividades y turnos, y lo envían a revisión.
- **Revisores** (jefaturas): aprueban o rechazan los roles pendientes y las solicitudes de modificación. Para aprobar se necesita el permiso de acción **Aprobar roles de turno** en el rol del sistema del usuario y, si ese rol no tiene **Alcance global**, ser el empleado marcado como **Jefe de este servicio** del servicio del rol (ver [Empleados](../recursos-humanos/empleados.md)).

!!! warning "Importante"
    Quien elaboró un rol no puede aprobarlo, y quien solicitó una modificación no puede aprobarla: siempre debe revisarlo otra persona.

## Categorías de personal y modalidades

En el menú **Creacion de Roles** hay un subgrupo por cada categoría de personal y, dentro de él, una opción por modalidad de rol:

| Categoría de personal | Modalidades disponibles |
|---|---|
| **Prof. Salud - Médicos** | Rol Ordinario · Rol Horas Complementarias · Rol de Retén · Rol Ordinario sin Actividad |
| **Otros Prof. de la Salud** | Rol Ordinario · Rol Horas Complementarias · Rol de Retén · Rol Ordinario con Actividad · Rol Horas Complementarias con Actividad |
| **Residentes de Medicina** | Rol Ordinario |
| **Técnicos y Auxiliares** | Rol Ordinario · Rol Horas Complementarias · Rol de Retén · Rol Ordinario con Actividad |
| **Internos de Medicina** | Rol de Turnos |

En total son 15 combinaciones de categoría y modalidad.

## Submódulos

| Página | Para qué sirve |
|---|---|
| [Creacion de Roles](creacion-de-roles.md) | Crear un rol en borrador, armar su programación y enviarlo a revisión. |
| [Bandeja de Roles](bandeja-de-roles.md) | Revisar los roles pendientes y aprobarlos o rechazarlos. |
| [Solicitudes de Modificacion](solicitudes-de-modificacion.md) | Revisar las solicitudes para incorporar personal a un rol ya aprobado. |
| [Roles Aprobados](roles-aprobados.md) | Consultar la programación autorizada y solicitar incorporaciones de personal. |

## Ciclo de vida de un rol

```mermaid
stateDiagram-v2
    [*] --> Borrador: Nuevo Rol
    Borrador --> Pendiente: Enviar a revisión
    Pendiente --> Aprobado: Aprobar (jefatura)
    Pendiente --> Rechazado: Rechazar con motivo
    Rechazado --> Pendiente: Corregir y volver a enviar
    Aprobado --> Aprobado: Solicitud de modificación aprobada
    Borrador --> [*]: Eliminar
    Rechazado --> [*]: Eliminar
```

| Estado | Significado | Qué se puede hacer | Dónde se ve |
|---|---|---|---|
| **Borrador** | Rol en elaboración. | Agregar o quitar personal, actividades y turnos; enviar a revisión; eliminar. | Creación de Roles |
| **Pendiente** | Enviado a revisión; ya no se puede editar. | Aprobar o rechazar. | Bandeja de Roles |
| **Aprobado** | Programación autorizada y sincronizada con el Portal Hospital. | Consultar; solicitar incorporación de personal. | Roles Aprobados |
| **Rechazado** | Devuelto con el motivo del rechazo. | Corregir y volver a enviar; eliminar. | Creación de Roles |

## Flujo típico de trabajo

1. **Preparar los catálogos**: departamentos, servicios, actividades y horarios de guardia (en Mantenimiento), y las fichas completas del personal en [Empleados](../recursos-humanos/empleados.md).
2. **Crear el rol** en [Creación de Roles](creacion-de-roles.md): elegir categoría y modalidad, departamento, servicio, mes y año.
3. **Armar la programación**: agregar personal del servicio, asignar actividades a cada persona y definir los turnos (horario y días de la semana) de cada actividad.
4. **Revisar el diagnóstico** que muestra el sistema y corregir los errores.
5. **Enviar a revisión**. El rol pasa a **Pendiente**.
6. **Revisar** en la [Bandeja de Roles](bandeja-de-roles.md): aprobar o rechazar con motivo. Si se rechaza, el elaborador lo corrige y lo reenvía.
7. **Consultar** el rol vigente en [Roles Aprobados](roles-aprobados.md). Si hace falta incorporar a alguien, se envía una solicitud que se revisa en [Solicitudes de Modificacion](solicitudes-de-modificacion.md).

!!! note "Nota"
    Cada aprobación, rechazo o solicitud genera una notificación en SIGARH. Si al aprobar un rol algunas citas de Consulta Externa quedan sin médico, el sistema también avisa cuántas citas requieren reprogramación.
