# Gestion Cupos

Este informe muestra, para cada programación médica de un rango de fechas, cuántos cupos tiene, cuántos se usaron con citas y cuántos quedan disponibles.

**Ruta de menú:** Portal Hospital › Informes › Gestion Cupos
**Permiso necesario:** módulo *Informes* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Gestión de Cupos**. Tiene los filtros **Desde**, **Hasta** y **Médico** (con la opción **Todos**) y los botones **CSV** y **Buscar**.

Encima de la tabla se indica cuántas programaciones hay (por ejemplo, "40 programaciones"), ordenadas por fecha y hora de inicio.

| Columna | Qué muestra |
|---|---|
| **Código** | Código de la programación médica. |
| **Fecha** | Día de la programación. |
| **Turno** | Turno de la programación. |
| **Médico** | Médico programado. |
| **Servicio** | Servicio de la programación. |
| **Estado** | Estado de la programación (por ejemplo, **activo**). |
| **Cupos totales** | Cupos que caben en el horario de la programación, según su tiempo promedio de atención. |
| **Usados** | Citas de la programación que no están canceladas. |
| **Disponibles** | Cupos totales menos usados. |
| **% Ocupación** | Porcentaje de cupos usados. |

Si no hay programaciones en el rango, aparece "Sin programaciones en este rango."

## Consultar los cupos

1. Elija las fechas **Desde** y **Hasta**.
2. Si quiere ver un solo médico, elíjalo en **Médico**. Deje **Todos** para ver a todos.
3. Haga clic en **Buscar**.
4. Para descargar el informe, haga clic en **CSV**. Se descarga el archivo `gestion-cupos.csv` con el mismo filtro aplicado.

!!! note "Nota"
    Los cupos se calculan de la misma forma que en el agendamiento de Consulta Externa. Las citas canceladas liberan el cupo y no se cuentan como usadas. Para separar citas, vea [Agendamiento](../admision/agendamiento.md).
