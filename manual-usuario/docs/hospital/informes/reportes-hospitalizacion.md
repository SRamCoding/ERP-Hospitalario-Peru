# Reportes de Hospitalizacion

Este informe calcula los indicadores de hospitalización de un rango de fechas: ingresos, altas, promedio de estancia, días-cama ocupados y porcentaje de ocupación, además de los ingresos por especialidad.

**Ruta de menú:** Portal Hospital › Informes › Reportes de Hospitalizacion
**Permiso necesario:** módulo *Informes* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Reportes de Hospitalización**. Tiene los filtros **Desde** y **Hasta** y el botón **Buscar**. Este informe no tiene descarga en CSV.

**Tarjetas de indicadores:**

| Tarjeta | Qué significa |
|---|---|
| **Ingresos** | Hospitalizaciones con fecha de ingreso dentro del rango. |
| **Altas** | Hospitalizaciones con fecha de alta dentro del rango. |
| **Promedio de estancia (días)** | Promedio de días hospitalizados de los pacientes dados de alta en el rango. Se cuentan el día de ingreso y el día de alta. Muestra "—" si no hubo altas. |
| **Días-cama ocupados** | Suma de los días que cada paciente ocupó una cama dentro del rango. Debajo se indica el porcentaje de ocupación y el total de camas activas del hospital. |

**Tabla Ingresos por especialidad:** cada especialidad de ingreso con su número de ingresos en el rango, de mayor a menor. Si no hubo ingresos, aparece "Sin ingresos en este rango."

!!! note "Cómo se calcula la ocupación"
    El porcentaje de ocupación compara los días-cama ocupados con el total de camas activas multiplicado por los días del rango. Si el hospital no tiene camas registradas, el porcentaje aparece como 0.

## Consultar los indicadores

1. Elija las fechas **Desde** y **Hasta**.
2. Haga clic en **Buscar**.
3. Revise las tarjetas y la tabla de especialidades.

!!! tip "Consejo"
    Para ver la situación de un solo día, ponga la misma fecha en **Desde** y **Hasta**. Para el detalle de los pacientes internados, vea [Hospitalizaciones](../hospitalizacion/hospitalizaciones.md).
