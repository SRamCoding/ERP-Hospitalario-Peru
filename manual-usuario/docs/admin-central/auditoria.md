# Auditorías

El grupo **Auditorías** permite revisar quién hizo qué y cuándo en el sistema. Hay dos pantallas: **Auditoria del ERP**, con las acciones generales de la plataforma, y **Auditoria por Hospital**, con las acciones realizadas dentro de un hospital concreto.

**Ruta de menú:** Admin Central › Auditorías
**Permiso necesario:** cuenta del panel Admin Central (las cuentas de solo lectura también pueden consultar).

## Auditoria del ERP

**Ruta de menú:** Admin Central › Auditorías › Auditoria del ERP

La pantalla **Auditoría del ERP** muestra el registro de acciones a nivel de todo el sistema: creación y edición de hospitales, cambios en el catálogo de módulos e inicios de sesión. No incluye las acciones realizadas dentro de cada hospital (para eso use [Auditoria por Hospital](#auditoria-por-hospital)).

### Vista general de la pantalla

- Botones de cabecera: **Refrescar** (vuelve a cargar) y **Exportar** (descarga la página visible en CSV).
- Indicadores: **Total Eventos** (en la página actual), **Eventos Hoy**, **Usuarios Activos** (usuarios distintos con eventos) y **Acción Más Frecuente**.
- Cuadro **Buscar por usuario, acción o descripción...**.
- Botones de filtro por tipo de acción, con su cantidad: **Todos**, **Login**, **Logout**, **Creados**, **Actualizados** y **Eliminados**.

Tabla de eventos (15 por página):

| Columna | Contenido |
|---|---|
| **Fecha** | Día y hora del evento. |
| **Usuario** | Quién realizó la acción. **Sistema** si fue una acción automática. |
| **Acción** | Descripción del evento. |
| **Tipo** | Tipo de acción (por ejemplo login, logout, created, updated, deleted). |
| **Sobre** | Elemento afectado. |
| **IP** | Dirección de red desde la que se realizó. |

En el pie se indica cuántos registros se muestran, el botón **Limpiar filtros** (si hay filtros) y las flechas de paginación.

### Ver el detalle de un evento

1. Haga clic en una fila (o selecciónela con el teclado y pulse **Enter**).
2. Se abre la ventana **Detalle del Evento** con fecha y hora completas, **Usuario**, **Acción**, **Descripción**, **Modelo** e **IP Address**.
3. Si el evento modificó datos, se muestran **Valores anteriores** y **Valores nuevos** para comparar el cambio.
4. Pulse **Cerrar** (o **Esc**) para volver.

### Eventos de auditoría pendientes

Si en algún momento el sistema no pudo guardar eventos de auditoría, aparece un aviso rojo en la parte superior, por ejemplo: "N eventos de auditoría no se pudieron registrar y esperan reintento." También puede indicar eventos guardados en el archivo de emergencia.

1. Pulse **Reintentar ahora**.
2. El aviso informa el resultado del último reintento (cuántos se recuperaron y cuántos tuvieron error).

Si quedan eventos con error tras el reintento, avise al soporte técnico.

### Exportar

**Exportar** descarga solo los eventos de la página que está viendo, con las columnas Fecha, Usuario, Acción, Descripción, Modelo e IP.

!!! tip "Consejo"
    Para descargar hasta los últimos 1000 eventos de una sola vez, use [Exportar Datos](reportes.md#exportar-datos) con la opción **Auditoría del ERP**.

## Auditoria por Hospital

**Ruta de menú:** Admin Central › Auditorías › Auditoria por Hospital

La pantalla **Auditoría por Hospital** muestra el registro de acciones de un hospital específico, incluyendo ambos paneles: SIGARH y Administrativo (Portal Hospital).

### Consultar la auditoría de un hospital

1. En **Selecciona un hospital**, elija el hospital (se muestra con su dominio).
2. Se cargan los indicadores y la tabla de eventos de ese hospital.

Mientras no elija un hospital verá el mensaje "Selecciona un hospital" y los botones **Refrescar** y **Exportar** estarán deshabilitados.

La pantalla funciona igual que **Auditoria del ERP**: mismos indicadores, buscador, filtros por tipo de acción, tabla, paginación, ventana **Detalle del Evento** y botón **Exportar** (descarga la página visible).

## Mensajes frecuentes

- "No hay registros de auditoría" — todavía no hay eventos para los filtros elegidos.
- "No se pudo cargar la lista de hospitales" — no se pudo obtener la lista para el selector; recargue la página.
- "Error de conexión" — pulse **Reintentar**; si persiste, avise al soporte técnico.
