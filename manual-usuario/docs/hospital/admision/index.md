# Admisión

El módulo **Admisión** es la puerta de entrada del paciente al hospital. Desde aquí se registra a los pacientes y se abre su historia clínica. También se revisan las agendas de los médicos, se separan y reprograman citas de Consulta Externa, se imprimen los tickets de cita y se lleva la lista de espera. Además, el módulo ofrece herramientas de comunicación interna (anuncios y mensajes) y una vista de las altas para el cierre administrativo.

**Ruta de menú:** Portal Hospital › Admisión
**Permiso necesario:** módulo *Admisión* habilitado en su perfil.

!!! note "Nota"
    Algunas pantallas de Admisión trabajan con los mismos datos que Consulta Externa. **Agendamiento**, **Citados** y **Programacion Medica** también están disponibles para usuarios con el módulo *Consulta Externa*. Buscar o registrar un paciente por DNI también está permitido a usuarios con el módulo *Emergencia*.

## ¿Quién usa este módulo?

- **Admisionistas y personal de ventanilla:** registran pacientes, separan citas, imprimen tickets, reprograman y llevan la lista de espera.
- **Personal de archivo o de cierre administrativo:** revisa las altas de Hospitalización y Emergencia.
- **Todo el personal con acceso al módulo:** publica y lee anuncios y se envía mensajes internos.

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Citados](citados.md) | Buscar las citas ya separadas, ver su detalle, imprimir el ticket y reprogramar (una por una o en bloque). |
| [Pacientes](pacientes.md) | Buscar, registrar y editar pacientes. Al registrar se crea la historia clínica. |
| [Altas](altas.md) | Ver las altas registradas en Hospitalización y en Emergencia (solo lectura). |
| [Agendamiento](agendamiento.md) | Ver las programaciones y sus cupos, citar pacientes, confirmar citas y cambiar su estado. |
| [Anuncios](anuncios.md) | Publicar avisos para el personal y activarlos o desactivarlos. |
| [Programacion Medica](programacion-medica.md) | Consultar las jornadas de los médicos generadas desde los roles aprobados en SIGARH. |
| [Lista Espera](lista-espera.md) | Anotar pacientes que esperan un cupo y marcarlos como atendidos o cancelados. |
| [Mensajito](mensajito.md) | Enviar y recibir mensajes cortos entre usuarios o a todo un rol. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Registrar paciente<br/>Pacientes] --> B[Revisar agenda del médico<br/>Programacion Medica]
    B --> C[Citar en un cupo libre<br/>Agendamiento]
    C --> D[Imprimir ticket y<br/>controlar citados<br/>Citados]
    D --> E[Confirmar cita<br/>pasa a Triaje]
    E --> F[Atención en<br/>Consulta Externa]
    F --> G[Revisar altas<br/>Altas]
    C -. sin cupo .-> H[Lista Espera]
    H -. cupo disponible .-> C
```

1. **Registrar al paciente.** En [Pacientes](pacientes.md), busque primero por DNI, número de historia o apellidos para no duplicar el registro. Si no existe, regístrelo con **Nuevo Paciente**. El sistema crea su historia clínica en ese momento.
2. **Revisar la programación médica.** En [Programacion Medica](programacion-medica.md) verá qué médicos atienden, qué día, en qué turno y horario. Estas jornadas provienen de los roles aprobados en SIGARH.
3. **Agendar la cita.** En [Agendamiento](agendamiento.md), elija la fecha y la programación, y pulse **Citar** sobre un cupo libre. La cita queda en estado **Separada** y recibe un número de cuenta.
4. **Controlar a los citados.** En [Citados](citados.md), busque las citas del día o de un rango de fechas, imprima el ticket del paciente y reprograme si el médico ya no cubre ese horario.
5. **Confirmar la cita.** Cuando el paciente se presenta, use **Confirmar Cita** en el detalle de la cita. La cita pasa a **Confirmada** y aparece en el módulo de Triaje.
6. **Alta.** Cuando el paciente recibe el alta en Hospitalización o en Emergencia, el registro aparece en [Altas](altas.md) para el cierre administrativo.

Si no hay cupos disponibles, registre al paciente en [Lista Espera](lista-espera.md). Cuando consiga un cupo, agende la cita y marque el registro como atendido.

## Estados de una cita

| Estado | Significado |
|---|---|
| **Separada** | La cita fue registrada en un cupo y espera que el paciente se presente. |
| **Confirmada** | El paciente se presentó y la cita se confirmó; ya está disponible para Triaje. |
| **Atendida** | El médico registró la atención (se marca desde Consulta Externa, no desde Admisión). |
| **Cancelada** | La cita se anuló; el cupo vuelve a quedar libre. |
| **No asistió** | El paciente no se presentó. |

El detalle de cada estado y lo que se puede hacer en cada uno se explica en [Agendamiento](agendamiento.md).
