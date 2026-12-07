# Panel de Camas

Vista general de la disponibilidad de camas del hospital. Muestra cada cama con su estado y, si está ocupada, el paciente que la ocupa.

**Ruta de menú:** Portal Hospital › Hospitalizacion › Panel de Camas
**Permiso necesario:** módulo *Hospitalizacion* habilitado en su perfil.

## Vista general de la pantalla

### Cabecera

Título **Panel de Camas** con el subtítulo "Vista general de disponibilidad hospitalaria". A la derecha, el botón **Actualizar**; después de cargar, el botón muestra la hora de la última carga (por ejemplo, "Actualizado 10:35"). Haga clic en él para recargar los datos.

### Indicadores

Seis tarjetas de resumen:

| Indicador | Qué muestra |
|---|---|
| **Total** | Número de camas (del hospital o del piso seleccionado). |
| **Disponibles** | Camas libres y su porcentaje del total. |
| **Ocupadas** | Camas con un paciente internado y su porcentaje. |
| **Reservadas** | Camas reservadas y su porcentaje. |
| **Mantenimiento** | Camas fuera de servicio y su porcentaje. |
| **Ocupación** | Porcentaje de ocupación ("X de Y camas"). |

### Filtros

| Filtro | Uso |
|---|---|
| **Piso** | **Todos los pisos** o un piso concreto. Al cambiarlo, los datos se recargan. |
| **Servicio** | **Todos los servicios** o un servicio concreto. |
| **Estado** | **Todos los estados**, **Disponible**, **Ocupada**, **Reservada** o **Mantenimiento**. |
| Caja de búsqueda | "Buscar cama o paciente...": busca por código o nombre de cama, habitación o nombre del paciente. No distingue mayúsculas ni tildes. |

### Tarjetas de camas

Las camas se agrupan por **piso y servicio**. Cada grupo indica sus habitaciones y cuántas camas están disponibles ("3 de 8 disponibles").

Cada tarjeta de cama muestra:

- El código de la cama y una etiqueta de color con su estado.
- La habitación (o "Habitación sin especificar") y el tipo de cama, si está registrado.
- Si está ocupada: el nombre del paciente y la fecha y hora de ingreso.
- Si está en mantenimiento: el texto "En mantenimiento".
- El enlace **Ver detalle**.

## Ver el detalle de una cama

1. Haga clic sobre la tarjeta de la cama.
2. Se abre la ventana **Cama** (código) con **Sala**, **Tipo** y **Estado**.
3. Si la cama está ocupada, se muestra el bloque **Información del Paciente**: **Paciente**, **DNI**, **N° Hospitalización** e **Ingreso**.
4. Haga clic en **Cerrar** (o fuera de la ventana) para volver.

## Estados de cama

| Estado | Color | Significado |
|---|---|---|
| **Disponible** | Verde | Libre; se puede asignar al admitir un paciente. |
| **Ocupada** | Rojo | Tiene un paciente internado. |
| **Reservada** | Ámbar | Reservada; no aparece como cama disponible al admitir. |
| **Mantenimiento** | Azul | Fuera de servicio. |

El estado **Ocupada** y el regreso a **Disponible** los cambia automáticamente el sistema al admitir y al dar de alta en [Hospitalizaciones](hospitalizaciones.md). Esta pantalla es solo de consulta.

## Validaciones y mensajes frecuentes

- "No se encontraron camas con estos filtros." — ninguna cama coincide; use **Limpiar filtros**.
- "No pudimos cargar el estado de las camas." — error de conexión; use **Reintentar**.

## Consejos

!!! tip "Consejo"
    El panel no se actualiza solo. Pulse **Actualizar** antes de decidir en qué cama ubicar a un paciente.
