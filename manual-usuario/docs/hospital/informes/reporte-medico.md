# Reporte por Medico

Este informe muestra la productividad de cada médico en un rango de fechas: sus citas de Consulta Externa, las atenciones que firmó en Consulta Externa y en Emergencia, y las interconsultas que generó.

**Ruta de menú:** Portal Hospital › Informes › Reporte por Medico
**Permiso necesario:** módulo *Informes* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Reporte por Médico**. Tiene los filtros **Desde** y **Hasta** y los botones **CSV** y **Buscar** (vea [Cómo se usan los filtros](index.md#como-se-usan-los-filtros)).

Encima de la tabla se indica cuántos médicos tuvieron actividad (por ejemplo, "12 médicos con actividad en el rango"). La lista está ordenada por nombre del médico.

| Columna | Qué muestra |
|---|---|
| **Médico** | Nombre del médico. |
| **DNI** | Documento del médico. |
| **Citas prog.** | Total de citas de sus programaciones de Consulta Externa con fecha dentro del rango. |
| **Atendidas** | Citas en estado atendida. |
| **No asistió** | Citas en las que el paciente no asistió. |
| **Canceladas** | Citas canceladas. |
| **Atenciones firmadas** | Total de atenciones firmadas en el rango y, entre paréntesis, cuántas fueron de Consulta Externa (CE) y cuántas de Emergencia (EMG). |
| **Interconsultas** | Interconsultas generadas desde las atenciones de Consulta Externa que firmó en el rango. |

!!! note "Nota"
    Solo aparecen los médicos con alguna actividad en el rango: que tengan una programación de Consulta Externa en esas fechas o que hayan firmado una atención de Emergencia. Si no hay ninguno, se muestra "Sin actividad médica registrada en este rango."

## Consultar el reporte

1. Elija las fechas **Desde** y **Hasta**.
2. Haga clic en **Buscar**.
3. Para descargar el reporte, haga clic en **CSV**. Se descarga el archivo `reporte-medico.csv`.

!!! tip "Consejo"
    Las atenciones se cuentan por la fecha en que se **firmaron**. Una atención que sigue en borrador no se cuenta.
