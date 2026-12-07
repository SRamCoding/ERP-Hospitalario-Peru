# Imagenes

El módulo **Imagenes** gestiona los estudios de imagenología (radiografías, ecografías, tomografías y otros del catálogo del hospital): recibe las órdenes, las agenda, registra la toma del estudio, permite redactar el informe con hallazgos e impresión diagnóstica, validarlo e imprimirlo.

**Ruta de menú:** Portal Hospital › Imagenes
**Permiso necesario:** módulo *Imagenes* habilitado en su perfil.

## ¿Quién lo usa?

- **Tecnólogos médicos** del servicio de imágenes: agendan los estudios y registran la toma.
- **Médicos radiólogos o responsables del informe**: redactan y validan el informe.
- **Personal de admisión del servicio**: imprime tickets y reimprime informes.

## Submódulos

Las cuatro pantallas trabajan sobre la misma lista de estudios agendados (movimientos de imagenología); cambian los filtros por defecto y los atajos disponibles.

| Submódulo | Para qué sirve |
|---|---|
| [Atenciones](atenciones.md) | Pantalla principal: bandeja de órdenes por atender, indicadores, agendamiento, toma del estudio, informe y validación. |
| [Tickets](tickets.md) | Ubicar estudios y descargar rápidamente el ticket del paciente. |
| [Hospitalizados](hospitalizados.md) | Estudios de pacientes hospitalizados (filtro **Hospitalización** activado por defecto). |
| [Reimpresiones](reimpresiones.md) | Estudios con informe validado, para volver a descargar el informe PDF. |

## Conceptos clave

- **Orden de imagen**: solicitud de uno o más estudios para un paciente. Llega desde Consulta Externa (cuando el médico indica imagen en la atención) o se registra en el propio módulo. Su número empieza con **OI**.
- **Movimiento (atención) de imagenología**: la realización del estudio de una orden en una fecha. Una orden tiene **un solo** movimiento. Su número empieza con **MI**.

## Flujo típico de punta a punta

1. **Llega la orden.** Aparece en la bandeja **Órdenes por atender** de [Atenciones](atenciones.md) en estado **pendiente**. Si no existe, se registra con **Crear orden**.
2. **Agendar.** Con **Agendar** se elige fecha, técnico responsable y se revisan los estudios y precios. Al pulsar **Guardar movimiento** el estudio queda **Agendado** y la orden pasa a **en_proceso**.
3. **Entregar el ticket.** Se descarga con **Ticket PDF** y se entrega al paciente.
4. **Tomar el estudio.** El tecnólogo pulsa **Registrar toma del estudio**: el estado pasa a **En proceso**.
5. **Redactar el informe.** Se completan **Técnica**, **Hallazgos** e **Impresión diagnóstica** de cada estudio y se guarda como borrador con **Guardar informe**.
6. **Validar.** Con **Guardar y validar informe** el estado pasa a **Atendido** (indicador **Informados**) y la orden a **completada**. El informe queda cerrado.
7. **Imprimir o reimprimir.** Se descarga con **Informe PDF**, o más tarde desde [Reimpresiones](reimpresiones.md).

Antes de validar, el estudio puede anularse indicando un motivo; la orden queda también **anulada**.

## Estados del estudio

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Pendiente: Orden registrada
    Pendiente --> Agendado: Agendar / Guardar movimiento
    Agendado --> EnProceso: Registrar toma del estudio
    EnProceso --> Atendido: Guardar y validar informe
    Agendado --> Anulado: Anular movimiento
    EnProceso --> Anulado: Anular movimiento
    EnProceso: En proceso
    Atendido --> [*]
    Anulado --> [*]
```

| Etapa | Estado de la orden | Estado del estudio (movimiento) |
|---|---|---|
| Orden recibida, sin agendar | **pendiente** | (aún no existe; aparece en **Órdenes por atender**) |
| Agendado | **en_proceso** | **Agendado** |
| Estudio tomado, informe en redacción | **en_proceso** | **En proceso** |
| Informe validado | **completada** | **Atendido** |
| Anulado | **anulada** | **Anulado** |

!!! warning "Importante"
    Un estudio **Atendido** o **Anulado** ya no puede modificarse ni anularse.
