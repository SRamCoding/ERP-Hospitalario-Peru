# Bandeja electronica

Resumen de las tareas pendientes del médico que ingresó al sistema: atenciones sin cerrar, citas de hoy por atender e interconsultas dirigidas a su especialidad.

**Ruta de menú:** Portal Hospital › Consulta Externa › Bandeja electronica
**Permiso necesario:** módulo *Consulta Externa* habilitado en su perfil y cuenta vinculada a una ficha de empleado (médico).

## Vista general de la pantalla

La pantalla se titula **Bandeja Electrónica** y tiene el botón **Actualizar** en la cabecera. Se divide en tres secciones, cada una con un contador:

| Sección | Qué muestra |
|---|---|
| **Atenciones pendientes de firmar** | Atenciones de sus programaciones que fueron registradas pero aún no se cerraron. Cada una muestra paciente, etiqueta **Borrador**, fecha, hora y especialidad. |
| **Citas de hoy pendientes de atender** | Sus citas de hoy que siguen en estado separada (todavía no confirmadas). Cada una muestra paciente, hora, HC y tipo de consulta. |
| **Interconsultas dirigidas a mi especialidad** | Interconsultas pendientes hacia cualquiera de sus especialidades, primero las urgentes. Cada una muestra paciente, la etiqueta **Urgente** o el origen, y el motivo. |

## Continuar una atención pendiente

1. En **Atenciones pendientes de firmar**, haga clic en el paciente.
2. Se abre la pantalla de la [Atención médica](atencion-medica.md).
3. Complete lo que falte y haga clic en **Cerrar atención**.

## Abrir una cita de hoy

Haga clic en el paciente dentro de **Citas de hoy pendientes de atender**. Se abre la pantalla de la atención de esa cita.

!!! note "Nota"
    Estas citas aún no están confirmadas. Para registrar la atención, la cita primero debe confirmarse en [Citas por Confirmar](citas-por-confirmar.md) y pasar por el [Registro de Triaje](registro-de-triaje.md).

## Interconsultas de su especialidad

Las interconsultas se muestran solo para información. Para programarlas como cita, siga el enlace **Admisión · Agendamiento** que aparece debajo de la lista.

## Mensajes frecuentes

- *"No tienes atenciones pendientes de firmar."*
- *"No tienes citas pendientes para hoy."*
- *"No hay interconsultas pendientes para tu especialidad."*
- *"Esta bandeja depende de tu vínculo como médico (empleado). Tu cuenta no tiene un empleado asociado, así que no hay tareas que mostrarte aquí."* — Este aviso aparece cuando las tres secciones están vacías. Si usted es médico y espera ver tareas, solicite que vinculen su cuenta a su ficha de empleado.
- *"No se pudo cargar la bandeja electrónica"* — Pulse **Actualizar**.

## Consejos

!!! tip "Consejo"
    Revise la bandeja al final de su turno: una atención que queda en **Borrador** no figura como atendida y la cita sigue pendiente.
