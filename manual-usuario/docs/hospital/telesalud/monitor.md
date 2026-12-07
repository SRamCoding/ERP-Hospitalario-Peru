# Monitor

Esta pantalla muestra las teleconsultas programadas para el día de hoy y el estado de cada una.

**Ruta de menú:** Portal Hospital › TeleSalud › Monitor
**Permiso necesario:** módulo *Telesalud* habilitado en su perfil.

## Vista general de la pantalla

En la cabecera está el botón **Actualizar**, que vuelve a cargar la lista. Encima de la tabla se indica la cantidad (por ejemplo, "5 teleconsultas hoy"). Las citas están ordenadas por hora de inicio.

| Columna | Qué muestra |
|---|---|
| **Hora** | Hora de inicio y de fin de la cita. |
| **Paciente** | Nombre del paciente. |
| **DNI** | Documento del paciente. |
| **Médico** | Médico de la programación virtual. |
| **Estado** | Estado de la cita: **separada**, **atendida**, **cancelada** o **no_asistio**. |

Se incluyen todas las citas de hoy de programaciones con modalidad VIRTUAL, aunque no tengan una solicitud registrada en [Formulario Solicitud](formulario-solicitud.md).

Si no hay ninguna, aparece "Sin teleconsultas programadas para hoy."

!!! note "Nota"
    La lista no se actualiza sola. Haga clic en **Actualizar** para ver los cambios de estado más recientes.
