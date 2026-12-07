# Solicitudes de Modificacion

Bandeja de las solicitudes para incorporar personal a un rol de turno ya aprobado. Las solicitudes se crean desde [Roles Aprobados](roles-aprobados.md) y aquí se aprueban o rechazan.

**Ruta de menú:** Portal SIGARH › Roles Pendientes › Solicitudes de Modificacion
**Permiso necesario:** submódulo *Solicitudes de Modificacion* del módulo *Roles Pendientes* habilitado en su perfil. Para **aprobar o rechazar** además se necesita el permiso de acción **Aprobar roles de turno** (con alcance global, o ser jefe del servicio del rol).

## Vista general de la pantalla

La pantalla **Solicitudes de Modificación** («Incorporaciones de personal a roles ya aprobados») tiene:

- **Filtros**: **Todas**, **Pendientes**, **Aprobadas**, **Rechazadas**.
- **Contador**: «N solicitudes».
- **Tabla** con las columnas **Modalidad**, **Período**, **Empleado propuesto**, **Solicitado por**, **Estado** y **Acciones** (icono del ojo, **Ver**).
- En la cabecera, el botón **Bandeja de Roles** para volver a la [Bandeja de Roles](bandeja-de-roles.md).

## Revisar una solicitud

1. Haga clic en el icono del ojo (**Ver**). Se abre **Solicitud de modificación**.
2. Revise:
    - **Modalidad**, **Período**, **Servicio**, **Empleado**, **Estado** y **Solicitado por**.
    - **Motivo**: el sustento escrito por quien solicitó.
    - **Programación propuesta**: las actividades propuestas (Actividad 1, Actividad 2...) y los días de cada turno. Si no se propuso ninguna, verá «Sin actividades propuestas.».

## Aprobar una solicitud

1. Con la solicitud en estado **Pendiente**, haga clic en **Aprobar**.
2. Confirme «¿Aprobar la solicitud? Se incorporará al empleado y su programación al rol.».

Al aprobar:

- El empleado y su programación propuesta se agregan al rol aprobado.
- El sistema vuelve a ejecutar el mismo diagnóstico que se exige al enviar y aprobar un rol; si la incorporación genera problemas (por ejemplo, choques de horario o una ficha incompleta), la solicitud no se aprueba y se muestra el detalle.
- Se sincroniza la programación médica del mes en el Portal Hospital y se genera una notificación.

## Rechazar una solicitud

1. Haga clic en **Rechazar**. Aparece el campo **Motivo del rechazo**.
2. Escriba el motivo (mínimo 5 caracteres).
3. Haga clic en **Confirmar rechazo** (o en **Cancelar**).

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | En espera de revisión. | Aprobar o rechazar. |
| **Aprobado** | El empleado se incorporó al rol. | Solo consultar. |
| **Rechazado** | No se incorporó. | Solo consultar. |

## Validaciones y mensajes frecuentes

- «Quien solicitó la modificación no puede aprobarla; debe revisarla otra persona.» — pida a otra persona con permiso que la revise.
- «No tiene permiso para aprobar modificaciones de roles de este servicio.» — su perfil no tiene el permiso o usted no es jefe de ese servicio.
- «La solicitud ya fue revisada.» — ya tiene una decisión.
- «El rol asociado ya no está aprobado.» — el rol cambió de estado; no se puede aplicar la solicitud.
- «El empleado ya pertenece a otro rol ordinario de este servicio y período.» — no puede estar en dos roles ordinarios del mismo servicio y período.
- «No se puede aprobar la modificación: ...» — corrija los problemas indicados (por ejemplo, en la ficha del empleado) y vuelva a intentarlo, o rechace la solicitud.
- «Esta solicitud no tiene un solicitante identificado de forma confiable; no se puede aprobar automáticamente. Contacte a soporte.» — consulte con el administrador.
- «El motivo es obligatorio» — escriba al menos 5 caracteres.
