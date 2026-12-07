# Citas por Confirmar

Pantalla donde enfermería confirma las citas que Admisión dejó separadas. Solo una cita confirmada puede pasar a triaje y luego a la atención médica.

**Ruta de menú:** Portal Hospital › Consulta Externa › Citas por Confirmar
**Permiso necesario:** módulo *Consulta Externa* habilitado en su perfil.

## Vista general de la pantalla

En la cabecera aparece el título **Citas por Confirmar** con el subtítulo *Consulta Externa · Confirmación de citas por enfermería* y el botón **Refrescar**.

Debajo hay cuatro indicadores:

| Indicador | Qué cuenta |
|---|---|
| **Total Pendientes** | Todas las citas separadas que se muestran. |
| **Para hoy** | Citas separadas con fecha de hoy. |
| **Para mañana** | Citas separadas con fecha de mañana. |
| **Próximas (2+ días)** | Citas separadas a partir de pasado mañana. |

En **Filtros** hay un único campo: **Fecha (vacía: todas)**. Si lo deja vacío, se listan todas las citas separadas; si elige una fecha, solo las de ese día. A la derecha se indica cuántos resultados hay.

La tabla **Citas Pendientes de Confirmación** tiene estas columnas:

| Columna | Contenido |
|---|---|
| **Paciente** | Nombre completo con sus iniciales. |
| **DNI** | Documento del paciente (— si no tiene). |
| **Fecha** | Fecha de la cita. |
| **Hora** | Hora de inicio y fin del cupo. |
| **Tipo Consulta** | Tipo de consulta registrado en la cita. |
| **Especialidad** | Especialidad de la programación. |
| **Acciones** | Iconos de la impresora, del check y del ojo (ver abajo). |

## Confirmar una cita

1. Si lo necesita, elija la fecha en **Fecha (vacía: todas)**.
2. Ubique al paciente en la tabla.
3. Haga clic en el icono del check (**Confirmar cita**).
4. La cita desaparece de la lista y aparece el mensaje *"Cita confirmada. Continúa en Registro de Triaje seleccionando la fecha de la cita."*
5. Para seguir con el paciente, haga clic en **Ir a Registro de Triaje**. Se abre el [Registro de Triaje](registro-de-triaje.md) ya filtrado por la fecha de la cita.

!!! note "Nota"
    Mientras se confirma una cita, los demás botones de confirmar quedan desactivados un momento. Espere a que termine antes de confirmar la siguiente.

## Imprimir el ticket de la cita

1. Haga clic en el icono de la impresora (**Imprimir ticket de cita**).
2. El sistema genera el comprobante de la cita en PDF para imprimirlo o entregarlo al paciente.

## Ver el detalle de la cita

Haga clic en el icono del ojo (**Ver detalle**). Se abre el detalle de la cita en el módulo de Admisión (agendamiento), donde se pueden revisar sus datos.

## Validaciones y mensajes frecuentes

- *"No hay citas pendientes"* — No existen citas separadas para la fecha elegida (o en total, si la fecha está vacía). Use **Refrescar** para volver a consultar.
- *"No se puede confirmar una cita en estado '...'"* — La cita ya no está separada (por ejemplo, ya fue confirmada, cancelada o atendida). Pulse **Refrescar**.
- *"La programación ya no está activa; reprograme la cita."* — El turno del médico fue desactivado. Admisión debe reprogramar la cita a otra programación.
- *"La programación requiere un rol aprobado vigente."* o *"La programación no cumple validaciones: ..."* — El turno del médico no está respaldado por un rol aprobado. Comuníquelo a la jefatura o a Recursos Humanos.
- *"No se pudo generar el comprobante de la cita"* — Falló la generación del ticket. Vuelva a intentarlo.
- *"Error al cargar citas pendientes"* / *"Error al confirmar la cita"* — Problema de comunicación. Pulse **Refrescar** e intente de nuevo.

## Consejos

!!! tip "Consejo"
    Al iniciar el turno, deje el filtro de fecha vacío y revise el indicador **Para hoy**: así sabe cuántos pacientes del día faltan confirmar.
