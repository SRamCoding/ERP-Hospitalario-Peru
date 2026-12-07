# Laboratorio

El módulo **Laboratorio** registra las órdenes de exámenes de laboratorio de los pacientes, las agenda según los cupos del día, controla la toma de muestra, permite registrar los resultados y emitir el informe validado. También incluye el registro de pruebas Covid.

**Ruta de menú:** Portal Hospital › Laboratorio
**Permiso necesario:** módulo *Laboratorio* habilitado en su perfil.

## ¿Quién lo usa?

- **Personal de laboratorio** (tecnólogos médicos, técnicos): agenda las órdenes, registra la toma de muestra, ingresa resultados y valida el informe.
- **Responsable del laboratorio**: configura los cupos diarios de atención.
- **Personal de admisión o apoyo**: registra órdenes que llegan en papel o de otros servicios.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Ordenes de Laboratorio](ordenes-de-laboratorio.md) | Registrar y consultar las órdenes de exámenes de cada paciente. |
| [Movimientos](movimientos.md) | Agendar la atención de una orden, registrar la toma de muestra, los resultados y validar el informe. |
| [Cupos](cupos.md) | Definir cuántas atenciones de laboratorio se pueden agendar por día. |
| [Ficha Covid](ficha-covid.md) | Registrar pruebas Covid y su resultado, e imprimir la ficha. |

En la parte superior de todas las pantallas del módulo hay pestañas (**Órdenes**, **Movimientos**, **Cupos**, **Ficha Covid**) para pasar de una a otra sin volver al menú.

## Conceptos clave

- **Orden**: la solicitud de uno o más exámenes para un paciente. Puede llegar desde Consulta Externa (cuando el médico indica laboratorio en la atención) o registrarse directamente en este módulo. Cada orden recibe un número que empieza con **OL**.
- **Movimiento**: la atención de laboratorio de una orden en una fecha concreta (lo que ocurre en el laboratorio). Cada orden puede tener **un solo** movimiento. Cada movimiento recibe un número que empieza con **ML**.
- **Cupo**: la cantidad máxima de movimientos que se pueden agendar en un día.

## Flujo típico de punta a punta

1. **Configurar cupos.** El responsable registra en [Cupos](cupos.md) la cantidad de atenciones disponibles para la fecha.
2. **Recibir u obtener la orden.** La orden llega desde Consulta Externa o se registra en [Ordenes de Laboratorio](ordenes-de-laboratorio.md). Queda en estado **pendiente**.
3. **Agendar.** Desde la orden (botón **Agendar laboratorio**) o desde [Movimientos](movimientos.md) (botón **Agregar**) se crea el movimiento con la fecha, el responsable de la toma y los exámenes. El movimiento queda **agendado** y la orden pasa a **en_proceso**. Se consume un cupo de esa fecha.
4. **Cobrar (si corresponde).** El detalle del movimiento muestra el estado de pago y un enlace para cobrar en Caja.
5. **Tomar la muestra.** El técnico pulsa **Registrar toma de muestra**. El movimiento pasa a **en_proceso**.
6. **Registrar resultados.** Se ingresan los parámetros de cada examen y se guardan como borrador con **Guardar resultados** las veces que sea necesario.
7. **Validar el informe.** Con **Guardar y validar informe** el movimiento pasa a **atendido**, la orden a **completada** y los resultados quedan cerrados.
8. **Imprimir.** Se descarga el informe con **Resultados PDF**.

En cualquier momento antes de validar, el movimiento puede anularse indicando un motivo; en ese caso la orden también queda **anulada** y el cupo se libera.

## Estados del movimiento y de la orden

```mermaid
stateDiagram-v2
    direction LR
    [*] --> pendiente: Orden registrada
    pendiente --> agendado: Agendar (crea el movimiento)
    agendado --> en_proceso: Registrar toma de muestra
    en_proceso --> atendido: Guardar y validar informe
    agendado --> anulado: Anular movimiento
    en_proceso --> anulado: Anular movimiento
    atendido --> [*]
    anulado --> [*]
```

| Etapa | Estado de la orden | Estado del movimiento |
|---|---|---|
| Orden registrada, aún sin agendar | **pendiente** | (no existe) |
| Agendada, esperando la toma de muestra | **en_proceso** | **agendado** |
| Muestra tomada, ingresando resultados | **en_proceso** | **en_proceso** |
| Informe validado | **completada** | **atendido** |
| Anulada | **anulada** | **anulado** |

!!! warning "Importante"
    Un movimiento **atendido** o **anulado** ya no puede modificarse ni anularse. Revise bien los resultados antes de pulsar **Guardar y validar informe**.
