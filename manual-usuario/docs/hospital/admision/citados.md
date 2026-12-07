# Citados

En esta pantalla se consultan las citas ya separadas, con filtros por paciente, fechas, médico y estado. Desde aquí se ve el detalle de cada cita, se imprime el ticket y se reprograman citas, una por una o varias a la vez.

**Ruta de menú:** Portal Hospital › Admisión › Citados
**Permiso necesario:** módulo *Admisión* o *Consulta Externa* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Pacientes Citados** (subtítulo *Admisión · Agenda autorizada desde SIGARH*). En la cabecera está el botón **Reprogramar bloque**, que se habilita cuando selecciona una o más citas y muestra cuántas lleva seleccionadas.

**Búsqueda:**

| Filtro | Descripción |
|---|---|
| **DNI** | Documento del paciente (acepta parte del número). |
| **Cuenta** | Número de cuenta de la cita (por ejemplo, CE-2026-000123). |
| **N.° historia** | Número de historia clínica. |
| **Apellido** | Apellido paterno o materno. |
| Fecha desde / Fecha hasta | Dos campos de fecha para limitar el rango. |
| **Todos los médicos** | Lista de médicos que aparecen en los resultados cargados. |
| **Todos los estados** | **Separada**, **Confirmada**, **Atendida**, **Cancelada** o **No asistió**. |

Botones: **Buscar** y **Limpiar** (borra todos los filtros y vuelve a buscar).

!!! note "Nota"
    Al entrar, la pantalla no aplica filtro de fecha: muestra las citas más recientes del hospital, pasadas y futuras. Use **Fecha desde** y **Fecha hasta** para ver un día o un periodo concreto. Cada búsqueda trae como máximo 200 citas; si busca un caso puntual, use los filtros.

**Listado de citados:** muestra el número de resultados y una tabla de 15 filas por página, con los botones **Anterior** y **Siguiente** y el texto *Mostrando X–Y de Z*.

| Columna | Qué muestra |
|---|---|
| Casilla | Para seleccionar la cita y reprogramarla en bloque. La casilla de la cabecera selecciona todas las citas que se pueden reprogramar. |
| **Paciente** | Nombre; **DNI** y **Tel**; **HC** (historia clínica), **Cta** (número de cuenta) y el código corto de la cita. |
| **Fecha y hora** | Fecha de la programación y hora del cupo. |
| **Atención** | Especialidad o servicio, médico y modalidad (por defecto, **PRESENCIAL**). |
| **Seguro** | Seguro del paciente o fuente de financiamiento de la cita. |
| **Estado** | Estado de la cita. Puede mostrar además la alerta **Requiere reprogramar**. |
| **Acciones** | Botón de tres puntos (**Acciones rápidas**). |

### Alerta "Requiere reprogramar"

La etiqueta **Requiere reprogramar** aparece cuando el médico de la cita **ya no cubre ese horario**: por ejemplo, porque tiene licencia o vacaciones, o porque el horario se dio de baja en SIGARH. La cita no se cancela sola: usted debe reprogramarla y avisar al paciente.

## Buscar citas

1. Complete uno o varios filtros.
2. Pulse **Buscar**.
3. Si no hay resultados, verá *No se encontraron citas*.

## Ver el detalle de una cita

1. Pulse el botón de tres puntos en la fila.
2. Elija **Ver detalle**.
3. Se abre la ventana **Detalle de la cita** con: **Paciente**, **N.° cuenta**, **DNI**, **Teléfono**, **Historia clínica**, **Especialidad**, **Servicio**, **Médico**, **Fecha y hora**, **Seguro** y **Estado**.
4. Pulse **Imprimir ticket** para obtener el ticket, o **Cerrar** para salir.

## Imprimir el ticket de una cita

1. Pulse el botón de tres puntos en la fila.
2. Elija **Imprimir ticket**.
3. El ticket se abre en PDF en una pestaña nueva, listo para imprimir en ticketera.

El contenido del ticket se describe en [Agendamiento › Ticket de cita](agendamiento.md#ticket-de-cita).

## Reprogramar una cita

Solo se pueden reprogramar citas que **no** estén **Atendidas** ni **Canceladas**.

1. Pulse el botón de tres puntos en la fila y elija **Reprogramar**.
2. Se abre la ventana **Reprogramación de cita**, con los datos actuales de la cita (paciente, fecha, hora y médico).
3. Complete los campos (tabla siguiente).
4. Pulse **Reprogramar**. Para salir sin cambios, pulse **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Fecha destino** | Sí | Fecha nueva. Al cambiarla se cargan las programaciones de ese día. |
| **Programación autorizada en SIGARH** | Sí | Médico, especialidad (o servicio), turno y horario. Solo aparecen programaciones generadas desde roles de SIGARH. |
| **Cupo libre** | Sí | Horario libre dentro de la programación elegida. |
| **Mensaje para el paciente** | No | Hasta 500 caracteres. Se agrega a la observación de la cita como "Reprogramación: …". |

La cita conserva su paciente, su número de cuenta y su estado; solo cambian la programación y el horario.

## Reprogramar varias citas en bloque

Use esta opción cuando un médico deja de atender un turno y hay que mover a todos sus pacientes a otra programación.

1. Marque la casilla de cada cita que quiere mover (o la casilla de la cabecera para marcar todas las que se pueden reprogramar).
2. Pulse **Reprogramar bloque (N)**.
3. En la ventana **Reprogramación en bloque** (indica cuántos pacientes seleccionó), elija la **Fecha destino** y la **Programación autorizada en SIGARH**.
4. Opcionalmente, escriba un **Mensaje para el paciente**.
5. Pulse **Reprogramar**.

El sistema asigna **en orden** los primeros cupos libres de la programación elegida (*Se asignarán consecutivamente los primeros N cupos libres de la programación*). Las citas se ordenan por su hora original, de modo que el paciente que estaba más temprano recibe el primer cupo libre.

!!! tip "Consejo"
    En el mensaje de la reprogramación en bloque puede escribir la palabra **{paciente}**: el sistema la reemplaza por el nombre de cada paciente en la observación de su cita.

!!! warning "Importante"
    - La programación de destino debe tener al menos tantos cupos libres como citas seleccionadas.
    - No se pueden reprogramar citas **Atendidas** o **Canceladas** (su casilla aparece deshabilitada).
    - No se pueden reprogramar citas que ya tienen **triaje** registrado.

## Estados

| Estado | Color de la etiqueta | Se puede reprogramar |
|---|---|---|
| **Separada** | Ámbar | Sí |
| **Confirmada** | Azul | Sí, si aún no tiene triaje |
| **Atendida** | Verde | No |
| **Cancelada** | Rojo | No |
| **No asistió** | Gris | Sí |

Para confirmar, cancelar o marcar **No asistió**, use el detalle de la cita en [Agendamiento](agendamiento.md).

## Validaciones y mensajes frecuentes

- "Selecciona una programación y un cupo libre" — Falta elegir la programación o, en la reprogramación individual, el cupo.
- "No se pudo cargar la programación SIGARH" / "No se pudieron cargar los cupos" — Error al traer los datos. Cambie la fecha o vuelva a intentarlo.
- "La programación seleccionada no está autorizada en SIGARH" — Solo se puede reprogramar a programaciones activas que provienen de un rol de SIGARH.
- "El horario ya no está disponible" — Otro usuario ocupó ese cupo. Elija otro.
- "Solo hay N cupos libres para M citas" — La programación de destino no tiene cupos suficientes. Elija otra o reduzca la selección.
- "No se pueden reprogramar citas atendidas o canceladas" — Quite esas citas de la selección.
- "La cita ya tiene triaje; no puede trasladar su registro clínico a otra programación." / "No puede reprogramar citas que ya tienen triaje." — La atención clínica ya comenzó.
- "No se puede reprogramar una cita atendida" / "No se puede reprogramar una cita cancelada" — El estado de la cita no permite moverla.
- "No se pudo generar el PDF" — Falló la generación del ticket. Intente de nuevo.
- "No se pudieron cargar los citados" — Error al buscar. Revise los filtros e intente de nuevo.
