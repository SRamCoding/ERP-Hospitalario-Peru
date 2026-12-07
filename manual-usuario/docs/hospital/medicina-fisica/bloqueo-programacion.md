# Bloqueo de Programación

Bloquea una programación para que no acepte nuevas reservas (por ejemplo, por ausencia del tecnólogo o mantenimiento del equipo), y la desbloquea cuando se normaliza.

**Ruta de menú:** Portal Hospital › Medicina Fisica › Bloqueo de Programación
**Permiso necesario:** módulo *Medicina Fisica* habilitado en su perfil.

## Vista general de la pantalla

- Campo **Fecha** (por defecto, hoy). Al cambiarlo se cargan las programaciones de esa fecha.
- **Tabla** (con el total de programaciones):

| Columna | Contenido |
|---|---|
| **Programa** | Programa de terapia. |
| **Tecnólogo** | Tecnólogo de la programación. |
| **Turno** | Turno y horario. |
| **Estado** | **activo** o **bloqueado**. |
| **Motivo** | Motivo del bloqueo, si lo hay. |
| (acción) | **Bloquear** (icono del candado cerrado) o **Desbloquear** (icono del candado abierto). |

## Bloquear una programación

1. Haga clic en **Bloquear** en la fila de una programación activa.
2. Escriba el **Motivo del bloqueo** y haga clic en **Aceptar**. Si lo deja vacío, no se bloquea.
3. Verá "Programación bloqueada.".

Mientras esté bloqueada, no se pueden reservar cupos en ella ni usarla como destino de una [reprogramación en bloque](reprogramaciones-bloque.md). Las sesiones ya reservadas se mantienen.

## Desbloquear una programación

Haga clic en **Desbloquear** en la fila. Verá "Programación desbloqueada." y vuelve a aceptar reservas.

## Validaciones y mensajes frecuentes

- "La programación ya está en estado '…'" — ya estaba bloqueada.
- "La programación no está bloqueada".
- "Programación no encontrada".
