# Resumen Teleconsultas

Este resumen muestra la actividad de telesalud de un rango de fechas: cuántas citas virtuales hubo, cuántas teleconsultas se firmaron, la tasa de no asistencia y el detalle por médico y por especialidad.

**Ruta de menú:** Portal Hospital › TeleSalud › Resumen Teleconsultas
**Permiso necesario:** módulo *Telesalud* habilitado en su perfil.

## Vista general de la pantalla

Tiene los filtros **Desde** y **Hasta** (obligatorios) y el botón **Buscar**. Al abrir la pantalla, el rango va del primer día del mes actual hasta hoy y el resumen se carga automáticamente.

**Tarjetas:**

| Tarjeta | Qué significa |
|---|---|
| **Citas virtuales programadas** | Citas de programaciones con modalidad VIRTUAL cuya fecha está dentro del rango, en cualquier estado. |
| **Teleconsultas firmadas** | Atenciones de citas virtuales firmadas dentro del rango. |
| **Tasa de no asistencia** | Porcentaje de citas virtuales en las que el paciente no asistió. Debajo se indica la cantidad. La tarjeta se resalta cuando la tasa supera el 20 %. |

**Tablas:**

- **Por médico:** cada médico con sus **Teleconsultas firmadas**, de mayor a menor. Si no hay, aparece "Sin teleconsultas firmadas en este rango."
- **Por especialidad:** cada especialidad con su número de **Citas** virtuales. Si no hay, aparece "Sin datos en este rango."

## Consultar el resumen

1. Elija las fechas **Desde** y **Hasta**.
2. Haga clic en **Buscar**.
3. Revise las tarjetas y las tablas.

## Validaciones y mensajes frecuentes

- "fecha_hasta no puede ser anterior a fecha_desde" — Corrija el rango de fechas.
- "No se pudo completar la operación." — Vuelva a intentarlo.
