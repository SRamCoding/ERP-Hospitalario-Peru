# Registro de Raciones

Registra las raciones alimentarias que corresponden a cada persona del personal en una fecha, y permite marcar su entrega desde la misma lista.

**Ruta de menú:** SIGARH › Nutricion › Registro de Raciones
**Permiso necesario:** módulo *Nutricion*, submódulo *Registro de Raciones*, habilitado en su perfil. Para usar el botón **Entregar** necesita además el submódulo *Entrega de Raciones*.

## Vista general de la pantalla

La pantalla se titula **Registro de Raciones** ("Control de raciones alimentarias del personal"). Arriba a la derecha está el botón **Nueva Ración**.

Debajo hay un filtro **Fecha:**, que por defecto muestra el día de hoy, y un contador: "N raciones — N entregadas (de las cargadas)".

| Columna | Contenido |
|---|---|
| **DNI** | DNI de la persona. |
| **Nombre** | Nombre completo. |
| **Dependencia** | Dependencia o servicio donde trabaja. |
| **Tipo Ración** | DESAYUNO, ALMUERZO, CENA o REFRIGERIO. |
| **Estado** | **Entregado** o **Pendiente**. |
| (última columna) | Botón **Entregar** en las raciones pendientes. |

La lista carga 50 raciones a la vez; use **Cargar más** para ver las siguientes. Si no hay registros en la fecha, verá "No hay raciones para esta fecha".

## Registrar una ración

1. Haga clic en **Nueva Ración**.
2. Ingrese el **DNI** y elija el **Tipo de Ración**.
3. Escriba el **Nombre Completo** y la **Dependencia / Servicio**.
4. Revise la **Fecha** (por defecto, hoy).
5. Opcionalmente agregue una **Observación**.
6. Haga clic en **Guardar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **DNI** | Sí | Exactamente 8 dígitos. |
| **Tipo de Ración** | Sí | **DESAYUNO** (por defecto), **ALMUERZO**, **CENA** o **REFRIGERIO**. |
| **Nombre Completo** | Sí | Máximo 255 caracteres. |
| **Dependencia / Servicio** | Sí | Máximo 255 caracteres. |
| **Fecha** | Sí | Día de la ración. |
| **Observación** | No | Indicaciones especiales. |

La ración se crea siempre en estado **Pendiente**.

!!! note "Una ración por tipo, persona y día"
    Una misma persona puede tener varias raciones el mismo día (por ejemplo, desayuno y almuerzo), pero no dos raciones del mismo tipo en la misma fecha.

## Entregar desde la lista

En la fila de una ración **Pendiente**, haga clic en **Entregar**. La ración pasa a **Entregado** y se registra la hora de entrega.

Para entregar buscando por DNI, use [Entrega de Raciones](entrega-de-raciones.md).

## Validaciones y mensajes frecuentes

- "El DNI debe tener 8 dígitos" — Corrija el DNI.
- "El nombre completo no puede estar vacío" / "La dependencia no puede estar vacío" — Complete el campo indicado.
- "Ya existe una ración de ... para el DNI ... en esta fecha." — Esa persona ya tiene registrada una ración de ese tipo para ese día.
- "La ración ya fue entregada" — Otra persona la entregó antes. Actualice la lista.
- "No se pudo registrar la entrega" — Puede que su perfil no tenga el submódulo *Entrega de Raciones*.
- "Error al cargar las raciones" — Cambie la fecha o recargue la página.
