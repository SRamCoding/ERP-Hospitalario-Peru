# Censo Diario

Reporte de los pacientes que estuvieron internados en una fecha determinada, con el resumen de camas, ingresos y altas del día. Se puede descargar en PDF o CSV.

**Ruta de menú:** Portal Hospital › Hospitalizacion › Censo Diario
**Permiso necesario:** módulo *Hospitalizacion* habilitado en su perfil.

## Vista general de la pantalla

- **Cabecera:** título **Hospitalización · Censo Diario** y botón **Actualizar**.
- Campo **Fecha** (por defecto, la fecha de hoy).
- **Tabla de resumen:**

| Columna | Contenido |
|---|---|
| **Camas totales** | Camas activas registradas en el hospital. |
| **Internados** | Pacientes que estuvieron hospitalizados en algún momento de esa fecha. |
| **Ingresos del día** | Pacientes que ingresaron en esa fecha. |
| **Altas del día** | Pacientes que salieron de alta en esa fecha. |

- Botones **PDF** y **CSV** para descargar el reporte.
- **Tabla de detalle:** **N.° hospitalización**, **Paciente**, **Cama**, **Diagnóstico** y **Días internado**.

Este reporte no tiene registro manual: se calcula a partir de las hospitalizaciones.

## Consultar el censo de una fecha

1. Seleccione la fecha en el campo **Fecha**. El censo se carga automáticamente.
2. Revise el resumen y la lista de pacientes.

Si no hubo internados, la tabla muestra "Sin internados en esta fecha.".

!!! note "Nota"
    **Días internado** cuenta el día de ingreso como día 1 y llega hasta la fecha consultada (o hasta el alta, si fue antes).

## Descargar el censo

1. Seleccione la fecha.
2. Haga clic en:
    - **PDF**: documento con el logo y nombre del hospital, el resumen y la lista de pacientes internados (incluye DNI).
    - **CSV**: archivo para hojas de cálculo con número de hospitalización, paciente, DNI, cama, diagnóstico, fecha de ingreso, días internado y origen.
