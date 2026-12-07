# Reportes del sistema

El grupo **Reportes del sistema** ofrece tres pantallas para analizar y descargar información de toda la plataforma: el reporte mensual de actividad, el reporte de hospitales y sus módulos, y la exportación de datos a CSV.

**Ruta de menú:** Admin Central › Reportes del sistema
**Permiso necesario:** cuenta del panel Admin Central (las cuentas de solo lectura también pueden usar estos reportes).

## Reportes mensuales

**Ruta de menú:** Admin Central › Reportes del sistema › Reportes mensuales

La pantalla **Reporte Mensual del Sistema** resume la actividad de la plataforma en un mes determinado.

### Consultar el reporte

1. En **Hospital**, deje **Todos los hospitales** o elija uno en particular.
2. En **Mes** y **Año**, elija el período (se ofrecen el año actual y los 4 anteriores).
3. El reporte se actualiza automáticamente cada vez que cambia un filtro. Mientras se genera verá "Cargando reporte...".

Al entrar, el reporte muestra el mes en curso.

### Indicadores

Cada indicador lleva una etiqueta que aclara su alcance: **hoy** (estado actual del sistema) o **del mes** (datos reales del período elegido).

| Indicador | Alcance | Qué muestra |
|---|---|---|
| **Hospitales Activos** | hoy | Hospitales activos en este momento. |
| **Pacientes Nuevos** | del mes | Pacientes registrados en el período. |
| **Hospitales Registrados** | del mes | Hospitales creados en el período. |
| **Usuarios Centrales Nuevos** | del mes | Cuentas centrales creadas en el período. Al filtrar por un hospital muestra **No aplica**, porque estas cuentas no pertenecen a un hospital puntual. |

### Avisos del reporte

- **Nota** sobre el alcance: recuerda que "Hospitales Activos" y las columnas Usuarios, Módulos y Estado reflejan el estado **actual**, no el del mes consultado. Puede añadir que "Pacientes Nuevos" no incluye hospitales que hoy están inactivos.
- **Dato parcial**: indica cuántos hospitales se pudieron consultar. Los totales no incluyen los hospitales marcados como "No se pudo consultar".
- **Nota** sobre métricas pendientes: citas, emergencias y altas todavía no se agregan a este reporte.

### Tablas

- **Cobertura de Módulos (Top 10)**: **Módulo**, **Hospitales** (cuántos lo tienen sobre el total) y **Cobertura** (%).
- **Hospitales — Resumen del Período**: **Hospital** (con su dominio), **Estado** (hoy), **Pacientes Nuevos** (del mes), **Usuarios** (hoy), **Módulos** (hoy) y **Registrado** (fecha de creación). Si un hospital no respondió, en **Pacientes Nuevos** aparece **No se pudo consultar**.
- **Hospitales Registrados en el Período**: nombre, dominio y fecha de registro de cada hospital creado en el mes. Si no hubo ninguno: "Sin hospitales registrados en este período."

### Mensajes frecuentes

- "Espere unos segundos antes de generar otro reporte" — se pidieron varios reportes seguidos; espere unos segundos y cambie de nuevo el filtro.
- "El reporte esta tardando mas de lo esperado. Intente nuevamente en unos minutos." — el reporte no terminó de generarse a tiempo.
- "No se pudo generar el reporte" / "No se pudo encolar el reporte; intente nuevamente" — vuelva a intentarlo; si persiste, avise al soporte técnico.

## Hospitales y Módulos

**Ruta de menú:** Admin Central › Reportes del sistema › Hospitales y Módulos

La pantalla **Reporte de Hospitales y Módulos** muestra qué módulos tiene activos cada hospital **activo** de la plataforma.

### Vista general

- Indicadores de resumen: **Hospitales activos**, **Promedio de módulos por hospital** y **Módulos distintos en uso**.
- Cuadro **Buscar hospital...**: filtra por nombre o dominio.
- Una tarjeta por hospital con:
    - Nombre, dominio y nivel.
    - Barra de proporción y contadores de módulos **App**, **SIGARH** y **en total**.
    - Botón **Ver módulos** / **Ocultar módulos**: despliega la lista de módulos agrupada en **Panel Hospitalario** y **SIGARH**.

### Exportar a CSV

1. Si lo desea, filtre los hospitales con el buscador.
2. Pulse **Exportar CSV** en la cabecera.
3. Se descarga un archivo con las columnas **Hospital**, **Dominio**, **Nivel MINSA**, **Módulos App**, **Módulos SIGARH**, **Total** y **Módulos Activos**.

!!! note "Nota"
    El CSV incluye solo los hospitales que se ven en pantalla según la búsqueda aplicada.

## Exportar Datos

**Ruta de menú:** Admin Central › Reportes del sistema › Exportar Datos

La pantalla **Exportar Datos** descarga hospitales, usuarios o el registro de auditoría en formato CSV, que puede abrirse con Excel u otra hoja de cálculo.

### Descargar un archivo

1. En **Selecciona qué exportar**, elija **Hospitales**, **Usuarios** o **Auditoría del ERP**.
2. Si eligió **Auditoría del ERP**, elija también el **Límite de registros**: **Últimos 100**, **Últimos 500** o **Últimos 1000**.
3. Pulse **Descargar CSV**. El botón cambia a **Generando...** y, al terminar, verá "Archivo descargado correctamente."

| Opción | Columnas del archivo |
|---|---|
| **Hospitales** | Nombre, Dominio, Nivel, Estado, Módulos Activos, Total Módulos, Registrado |
| **Usuarios** | Nombre, Email, Rol, Panel, Estado, Hospital, Registrado |
| **Auditoría del ERP** | Fecha y hora, Usuario, Hospital, Acción, Modelo, Descripción, IP |

!!! warning "Importante"
    Al exportar **Usuarios**, si algún hospital no respondió verá el aviso "Atención: no se pudo consultar ... El CSV no incluye esos hospitales." Vuelva a exportar más tarde si necesita la lista completa.

### Mensajes frecuentes

- "No se pudo generar el archivo" — inténtelo de nuevo.
