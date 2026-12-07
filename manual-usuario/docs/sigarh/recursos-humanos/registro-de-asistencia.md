# Registro de Asistencia

Control diario de la entrada, la salida y el estado de asistencia de cada trabajador. El sistema calcula automáticamente los minutos de tardanza y las horas trabajadas.

**Ruta de menú:** Portal SIGARH › Recursos Humanos › Registro de Asistencia
**Permiso necesario:** submódulo *Registro de Asistencia* del módulo *Recursos Humanos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Registro de Asistencia** («Control diario de entrada, salida y tardanzas del personal») tiene:

- **Tarjetas de resumen** (calculadas sobre todos los registros que cumplen el filtro, no solo la página visible): **Registros**, **Con tardanza**, **Ausentes** y **Min. tardanza acum.**
- **Filtros**: **Día**, **Desde**, **Hasta**, un selector de empleado (**Todos los empleados**) y la casilla **Solo tardanzas**.
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Fecha** | Día del registro. |
| **Empleado** | Nombre y grupo ocupacional. |
| **Servicio / Actividad** | Texto de servicio y actividad. |
| **Programado** | Hora de entrada → hora de salida programadas. |
| **Real** | Hora de entrada → hora de salida reales. |
| **Tardanza** | Minutos de tardanza. |
| **H. trab.** | Horas trabajadas (entrada real a salida real). |
| **Estado** | Presente, Tardanza, Ausente o Justificado. |
| **Acc.** | Icono del lápiz (**Editar**) e icono de la papelera (**Eliminar**). |

- **Paginación** al pie: «Mostrando X–Y de Z registros», selector **Por página** (25, 50 o 100) y botones de primera página, **Anterior**, **Siguiente** y última página.
- El botón **Registrar** en la cabecera.

## Registrar la asistencia de un trabajador

1. Haga clic en **Registrar**. Se abre **Registrar Asistencia**.
2. En la sección **Empleado y Jornada**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Empleado** | Sí | Trabajador al que corresponde el registro. |
| **Fecha** | Sí | Por defecto, hoy. No puede ser una fecha futura. Si es feriado, se muestra el aviso «Esta fecha es feriado — el registro se permite igual.». |
| **Grupo ocupacional** | No | Se completa solo con el grupo del empleado. Determina la regla de tolerancia aplicada. |
| **Horario / Guardia programada** | No | Al elegirlo, se completan solas las horas programadas. |
| **Servicio** | No | Texto libre (hasta 100 caracteres). Ej.: Emergencia. |
| **Actividad** | No | Texto libre (hasta 100 caracteres). Ej.: Guardia diurna. |

3. En la sección **Horas y Estado**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Entrada programada** / **Salida programada** | No | Formato HH:MM. Se llenan solas si eligió un horario. |
| **Entrada real** / **Salida real** | No | Horas en que el trabajador realmente marcó. |
| **Estado** | No | Presente (por defecto), Tardanza, Ausente o Justificado. |
| **Observación** | No | Texto libre. |

4. Revise en el panel derecho la **Tardanza estimada** y las **Horas trabajadas**.
5. Haga clic en **Registrar** (guarda y vuelve a la lista) o **Crear y otro** (guarda y deja el formulario listo para otro registro).

## ¿Cómo se calcula la tardanza?

- Tardanza = (entrada real − entrada programada) − tolerancia de entrada.
- La tolerancia se toma de la regla activa en [Tolerancias](tolerancias.md) para el grupo ocupacional del registro. Si el empleado tiene una **Dependencia** en su ficha, primero se busca una regla para esa dependencia y ese grupo. Si no hay regla aplicable, la tolerancia es 0.
- Si la entrada real es poco después de medianoche y la programada era a última hora de la noche, el sistema considera que cruzó la medianoche.
- Si hay tardanza y el estado elegido era **Presente**, el sistema lo cambia a **Tardanza**. Al editar, si el estado es Presente o Tardanza, se ajusta según los minutos recalculados; los estados Ausente y Justificado no se modifican.
- La **Tardanza estimada** del formulario es solo referencial: no descuenta la tolerancia. El valor definitivo lo calcula el sistema al guardar.

!!! note "Nota"
    Cambiar una tolerancia no recalcula los registros anteriores; solo se aplica a los registros nuevos o a los que vuelva a guardar.

## Editar un registro

1. Haga clic en el icono del lápiz del registro.
2. La pantalla muestra el nombre del empleado y el subtítulo «Ajusta horas y estado — la tardanza se recalcula al guardar». El empleado no se puede cambiar.
3. Modifique la fecha, el grupo, el horario, el servicio, la actividad, las horas, el estado o la observación. Si cambia el horario, las horas programadas se reescriben.
4. Haga clic en **Guardar Cambios**.

El panel lateral muestra la **Tardanza registrada**, las **Horas trabajadas** y **Registrado por** (usuario que creó el registro).

## Eliminar un registro

Haga clic en el icono de la papelera y confirme «Eliminar este registro de asistencia?».

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Presente** | Asistió sin tardanza (después de la tolerancia). | Editar o eliminar. |
| **Tardanza** | Asistió con minutos de tardanza. | Editar o eliminar. |
| **Ausente** | No asistió. | Registrar una justificación; editar o eliminar. |
| **Justificado** | Ausencia cubierta por una justificación, licencia, vacación o cambio de turno aprobados. | Editar o eliminar. |

!!! tip "Consejo"
    No necesita marcar a mano el estado **Justificado** cuando existe un trámite aprobado: al aprobar una justificación, una licencia, una vacación o un cambio de turno, el sistema marca (o crea) automáticamente los registros de asistencia de esas fechas como **Justificado**.

## Validaciones y mensajes frecuentes

- «El empleado es requerido» — elija un empleado.
- «La fecha es requerida» — elija la fecha.
- «La fecha no puede ser futura» — la asistencia solo se registra para hoy o días anteriores.
- «La hora debe tener formato HH:MM» — revise las horas.
- «Sin registros para el filtro seleccionado» — cambie los filtros.
