# Agendamiento

En esta pantalla se separan las citas de Consulta Externa: usted elige la programación de un médico, ve sus cupos (horarios) y cita al paciente en un cupo libre. Desde aquí también se abre el detalle de cada cita para confirmarla, cambiar su estado o imprimir el ticket.

**Ruta de menú:** Portal Hospital › Admisión › Agendamiento
**Permiso necesario:** módulo *Admisión* o *Consulta Externa* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Agendamiento de Citas** (subtítulo *Consulta Externa · Gestión de citas médicas*).

**Indicadores** (parte superior):

| Indicador | Qué cuenta |
|---|---|
| **Programaciones Activas** | Programaciones que cumplen los filtros. |
| **Total Cupos** | Cupos de la programación seleccionada. |
| **Cupos Disponibles** | Cupos libres de la programación seleccionada. |
| **Cupos Ocupados** | Cupos ya tomados por una cita. |

**Filtros de Búsqueda:**

| Filtro | Descripción |
|---|---|
| **Servicio** | **Todos los servicios** o uno en particular. |
| **Especialidad** | **Todas las especialidades** o una en particular. |
| **Fecha** | Por defecto, la fecha de hoy. |

El botón **Limpiar filtros** quita el servicio y la especialidad y vuelve a la fecha de hoy. Al lado se ve cuántas programaciones se encontraron. Los resultados se actualizan apenas cambia un filtro.

**Paneles principales:**

- **Consultorios / Programaciones** (izquierda): una tarjeta por programación con el servicio o especialidad, el estado (**Activa** o **Inactiva**), el médico, el horario y el turno, y la descripción si la tiene.
- **Cupos** (derecha): al pulsar una programación se muestran sus cupos, numerados, con la fecha de la programación y el conteo *disponibles · ocupados*.

Cada cupo muestra su número, la hora de inicio y fin y:

- si está libre, el botón **Citar**;
- si está ocupado, el nombre del paciente y el botón **Ver Cita**.

!!! note "Nota"
    Los cupos se calculan dividiendo el horario de la programación entre el **tiempo promedio de atención** (por ejemplo, de 08:00 a 12:00 con 15 minutos salen 16 cupos). Una programación **Inactiva** no ofrece cupos: verá *No hay cupos disponibles para esta programación*.

## Citar a un paciente

1. Elija la **Fecha** y, si desea, el **Servicio** y la **Especialidad**.
2. En **Consultorios / Programaciones**, pulse la programación del médico.
3. En **Cupos**, pulse **Citar** en el horario libre que desee. Se abre la ventana **Citar Paciente**.
4. En la pestaña **Datos del Paciente**, escriba el DNI en *Buscar por DNI...* y pulse **Buscar** (o Enter).
    - Si el paciente existe, verá su nombre, **DNI** y **HC**. Para cambiarlo, pulse la **X** junto a sus datos.
    - Si no existe, aparece el registro rápido (vea [Registro rápido de paciente](#registro-rapido-de-paciente)).
5. Pase a la pestaña **Datos de la Cita**. Verá un resumen con **Servicio**, **Especialidad**, **Médico** y **Fecha/Hora**.
6. Complete los datos de la cita (tabla siguiente).
7. Pulse **Guardar Cita**. El botón solo se habilita cuando hay un paciente seleccionado.

La ventana se cierra y los cupos se actualizan: el horario aparece como ocupado con el nombre del paciente. La cita queda en estado **Separada** y el sistema le asigna automáticamente un **número de cuenta** con el formato **CE-año-número** (por ejemplo, CE-2026-000123). Caja usa ese número para ubicar y cobrar la consulta.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo de Consulta** | No | Texto libre. Ejemplo: Primera vez, Control, Emergencia. |
| **Observación** | No | Observaciones adicionales. |
| **Fuente Financiamiento** | No | Puede escribir o elegir de la lista de seguros activos del hospital (por ejemplo, SIS, EsSalud, Particular). |
| **Producto/Plan** | No | Plan de salud. |

### Registro rápido de paciente

Si el DNI buscado no está registrado, aparece el aviso *No se encontró el paciente. Regístralo rápidamente:* con estos campos, todos obligatorios:

| Campo | Obligatorio |
|---|---|
| **Primer Nombre** | Sí |
| **Apellido Paterno** | Sí |
| **Apellido Materno** | Sí |
| **Fecha Nacimiento** | Sí |
| **Sexo** | Sí (**Masculino** o **Femenino**) |

Pulse **Registrar y usar este paciente**. El paciente se registra con el DNI que buscó y queda seleccionado para la cita.

!!! tip "Consejo"
    El registro rápido solo guarda los datos mínimos. Después, complete la ficha del paciente (teléfono, domicilio, seguro) en [Pacientes](pacientes.md).

## Ver el detalle de una cita

Pulse **Ver Cita** en un cupo ocupado. Se abre la pantalla **Detalle de Cita**. El título muestra el nombre del paciente; debajo, el código de la cita, el estado y la fecha.

Secciones de la pantalla:

- **Paciente:** **Nombre Completo**, **DNI**, **N° Historia** y **Seguro**.
- **Datos de la Cita:** **Fecha**, **Horario**, **Médico**, **Especialidad**, **Servicio** y **Turno**.
- **Editar Cita:** campos que se pueden modificar (tabla siguiente).
- **Vista Previa** de cómo queda la cita.

A la derecha, el panel **Estado de la Cita** muestra el estado actual y una línea de tiempo (**Separada** → **Confirmada** → **Atendida** → **Cancelada** / **No Asistió**). También hay un **Resumen** y un panel de **Información Adicional**.

| Campo | Descripción |
|---|---|
| **Observación** | Observaciones de la cita. |
| **Fuente Financiamiento** | Seguro o fuente de pago (lista de seguros del hospital o texto libre). |
| **Producto/Plan** | Plan de salud. |
| **Estado de la Cita** | Muestra el estado actual. Si la cita está **Separada** o **Confirmada**, permite cambiarla a **Cancelada** o **No asistió**. |

Botones de la pantalla:

- **Imprimir ticket:** abre el ticket de la cita en PDF (vea [Ticket de cita](#ticket-de-cita)).
- **Confirmar Cita:** solo aparece si la cita está **Separada**.
- **Guardar Cambios:** guarda la observación, la fuente de financiamiento, el producto/plan y el estado.
- **Volver:** regresa a **Agendamiento de Citas**.

## Confirmar una cita

Confirme la cita cuando el paciente se presente para su atención.

1. Abra el detalle de la cita con **Ver Cita**.
2. Pulse **Confirmar Cita**.
3. Verá el mensaje *Cita confirmada. Ya aparece en el módulo de Triaje.*

La cita pasa a **Confirmada** y queda lista para que Enfermería registre el triaje.

!!! note "Citas pendientes de confirmación"
    Para ver juntas todas las citas que faltan confirmar, use la pantalla **Citas por Confirmar** del módulo Consulta Externa (Portal Hospital › Consulta Externa › Citas por Confirmar). Si entra a la dirección de citas pendientes de Admisión, el sistema lo lleva automáticamente a esa pantalla.

## Cancelar una cita o marcar que el paciente no asistió

1. Abra el detalle de la cita.
2. En **Estado de la Cita**, elija **Cancelada** o **No asistió**.
3. Pulse **Guardar Cambios**. Verá *Cambios guardados correctamente*.

Al cancelar una cita, su cupo vuelve a quedar **libre** para otro paciente.

!!! warning "Importante"
    - Solo se pueden cancelar o marcar como **No asistió** las citas **Separadas** o **Confirmadas**.
    - No se puede cambiar el estado si la cita ya tiene triaje registrado.
    - No se puede marcar **No asistió** una cita de una fecha futura.
    - El estado **Atendida** no se elige aquí: lo registra el médico al hacer la atención en Consulta Externa.

## Ticket de cita

El botón **Imprimir ticket** (aquí y en [Citados](citados.md)) abre en una pestaña nueva un PDF con formato de **ticketera térmica de 80 mm**. Desde esa pestaña puede imprimirlo o guardarlo. Mientras se genera, el botón muestra **Generando...**.

El ticket contiene:

- Logo, nombre, RUC, dirección y teléfono del establecimiento.
- El título **TICKET DE CITA · CONSULTA EXTERNA**.
- Un bloque destacado con el **N.° de cupo**, el día de la semana, la fecha y el horario.
- El estado de la cita (**SEPARADA**, **CONFIRMADA**, **ATENDIDA**, **CANCELADA** o **NO ASISTIÓ**).
- Paciente, DNI / Documento, Historia clínica, Especialidad, Servicio, Consultorio, Turno, Médico, Tipo de consulta, N.° cuenta, Financiamiento, Producto / plan y Observaciones (si las hay).
- Un **código QR** y el **código de cita** (por ejemplo, CITA-1A2B3C4D), con la leyenda *Presente este código en admisión para ubicar su cita.*
- Indicaciones para el paciente: presentarse 30 minutos antes con su DNI y el ticket, y comunicarse con el establecimiento si no puede asistir.
- Fecha y hora de emisión.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Separada** | Cita registrada; el paciente aún no se presenta. | Confirmar, cancelar, marcar No asistió (si la fecha ya llegó), reprogramar, imprimir ticket. |
| **Confirmada** | El paciente se presentó; la cita pasa a Triaje. | Cancelar o marcar No asistió (si no tiene triaje), reprogramar (si no tiene triaje), imprimir ticket. |
| **Atendida** | El médico registró la atención. | Solo consultar e imprimir ticket. |
| **Cancelada** | La cita se anuló y su cupo se liberó. | Solo consultar e imprimir ticket. |
| **No asistió** | El paciente no se presentó. | Consultar, imprimir ticket y reprogramar desde [Citados](citados.md). |

## Validaciones y mensajes frecuentes

- "Completa todos los campos del registro rápido" — Llene los cinco campos del registro rápido antes de pulsar **Registrar y usar este paciente**.
- "Ese cupo ya está ocupado" — Otro usuario tomó ese horario mientras usted llenaba los datos. Elija otro cupo.
- "La programación no existe o no está activa" — La programación fue desactivada. Elija otra.
- "El horario seleccionado no pertenece a la programación médica" — El horario ya no coincide con la programación (por ejemplo, cambió su horario). Vuelva a seleccionar la programación.
- "La programación requiere un rol aprobado vigente." / "La programación no cumple validaciones: …" — El rol del médico en SIGARH ya no está aprobado o tiene observaciones. Coordine con el área que gestiona los roles en SIGARH.
- "No se puede confirmar una cita en estado '…'" — Solo se confirman citas **Separadas**.
- "La programación ya no está activa; reprograme la cita." — El médico ya no cubre ese horario. Reprograme la cita desde [Citados](citados.md).
- "Confirme la cita con su acción específica. El estado atendida se registra desde la atención médica." — Intentó un cambio de estado no permitido.
- "La cita ya tiene triaje; continúe su atención clínica." — Ya no se puede cancelar ni marcar No asistió.
- "No puede marcar como no asistió una cita de una fecha futura." — Espere a la fecha de la cita.
- "Cita no encontrada" — La cita no existe o fue eliminada. Pulse **Volver al listado**.
- "No se pudo generar el comprobante de la cita" — Falló la generación del ticket. Intente de nuevo.
