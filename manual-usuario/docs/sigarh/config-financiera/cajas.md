# Cajas

Registra las cajas físicas de cobro del hospital (ventanillas o puntos de pago). En el Portal Hospital, el cajero elige una de estas cajas para abrir su turno.

**Ruta de menú:** SIGARH › Config. Financiera › Cajas
**Permiso necesario:** módulo *Config. Financiera*, submódulo *Cajas*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Cajas** ("Cajas de cobro del hospital"). Arriba a la derecha está el botón **Nueva Caja**.

La tabla muestra:

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre de la caja. |
| **Código** | Código (o "—"). |
| **Ubicación** | Lugar físico (o "—"). |
| **Cajero** | Empleado asignado (o "—"). |
| **Estado** | "abierta" o "cerrada". |
| **Activo** | Un visto verde si la caja está activa; un aspa gris si no. |
| (última columna) | Enlace **Editar**. |

Si no hay cajas, se muestra "No hay cajas registradas".

## Registrar una caja

1. Haga clic en **Nueva Caja**.
2. Complete los datos.
3. Haga clic en **Guardar**. Para salir sin grabar, haga clic en **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo, "Caja 1 - Consulta Externa". |
| **Código** | No | Código interno. |
| **Ubicación** | No | Lugar físico de la caja. |
| **Cajero Responsable** | No | Lista de empleados activos. Por defecto **Sin asignar**. |
| **Estado** | No | **Cerrada** (por defecto) o **Abierta**. |
| **Monto de Apertura (S/.)** | No | Número igual o mayor que 0. |
| **Descripción** | No | Texto libre. |
| **Activo** | No | Casilla marcada por defecto. Solo las cajas activas aparecen en el Portal Hospital. |

!!! warning "Importante"
    Deje la caja en estado **Cerrada**. La apertura y el cierre de turno se hacen desde Portal Hospital › Caja › Mi Caja: al abrir el turno, el sistema marca la caja como abierta y registra al cajero y el monto de apertura; al cerrarlo, la vuelve a marcar como cerrada. Si marca una caja como **Abierta** desde SIGARH, Mi Caja no permitirá abrir un turno en ella ("Esta caja ya tiene un turno abierto").

## Editar una caja

1. Haga clic en **Editar** en la fila de la caja.
2. Cambie los datos.
3. Haga clic en **Guardar cambios**.

Para retirar una caja de uso, desmarque **Activo** y guarde.

## Validaciones y mensajes frecuentes

- "El cajero indicado no existe en este hospital." — Recargue la página y vuelva a elegir el cajero.
- "Error al guardar" — Revise que el **Nombre** esté completo e inténtelo de nuevo.
- "Error al cargar las cajas" / "Error al cargar la caja" — No se pudieron leer los datos. Recargue la página.
