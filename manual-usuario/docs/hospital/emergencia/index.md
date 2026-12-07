# Emergencia

El módulo **Emergencia** registra el recorrido completo de un paciente que llega al servicio de emergencia: su admisión, el triaje con signos vitales y prioridad, la atención médica firmada y el destino que el médico decide (alta, atención ambulatoria, hospitalización, interconsulta, referencia o fallecimiento).

**Ruta de menú:** Portal Hospital › Emergencia
**Permiso necesario:** módulo *Emergencia* habilitado en su perfil.

## Quién lo usa

| Perfil | Qué hace en el módulo |
|---|---|
| Admisionista de emergencia | Busca o registra al paciente y crea la admisión. |
| Personal de triaje (enfermería) | Registra los signos vitales y asigna la prioridad (I, II o III). |
| Médico de emergencia | Registra la atención, los diagnósticos CIE-10 y el destino, y firma la atención con su PIN. |
| Personal de Hospitalización, Interconsultas y Referencias | Revisa las colas de pacientes derivados y los admite en su módulo. |

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Admisión de emergencia](admision-de-emergencia.md) | Registrar la llegada del paciente y abrir su cuenta de emergencia. |
| [Atenciones](atenciones.md) | Triaje, atención médica, destino del paciente y firma de la atención. |
| [Observación / Hospitalización](observacion-hospitalizacion.md) | Cola de pacientes que el médico derivó a hospitalización. |
| [Interconsultas](interconsultas.md) | Cola de pacientes que necesitan la evaluación de otra especialidad. |
| [Referencias](referencias.md) | Cola de pacientes que deben ser referidos a otro establecimiento. |

## Flujo típico de punta a punta

```mermaid
flowchart LR
    A[Admisión de emergencia] --> B[Triaje<br/>Prioridad I, II o III]
    B --> C[Atención de emergencia]
    C --> D{Destino}
    D -->|Alta / Atención Ambulatoria / Fallecido| E[Caso cerrado al firmar]
    D -->|Hospitalización| F[Cola Observación / Hospitalización]
    D -->|Interconsulta| G[Cola Interconsultas]
    D -->|Referencia| H[Cola Referencias]
```

1. **Admisión.** En **Admisión de emergencia**, el admisionista busca al paciente por DNI (o lo registra rápidamente si no existe, incluso como **No Identificado (NN)**), elige el **Servicio de Emergencia** y, si corresponde, los datos del acompañante. Al pulsar **Registrar Admisión**, el sistema asigna un número de cuenta de emergencia (por ejemplo, `EMG-2026-000015`) y abre directamente la pantalla de triaje.
2. **Triaje.** En **Triaje de Emergencia** se elige la **Prioridad** (I = grave, II = urgente, III = leve) y se registran los signos vitales. Al pulsar **Guardar Triaje**, el sistema abre la pantalla de atención.
3. **Atención.** En **Atención de Emergencia**, el médico registra el **Motivo de Consulta**, el **Examen Clínico**, los **Diagnósticos CIE-10**, el **Plan de Tratamiento** y el **Destino**. Luego pulsa **Registrar Atención** (borrador) y, cuando está conforme, **Firmar Atención** con su PIN de firma.
4. **Destino.** Al firmar:
    - Si el destino es **Alta**, **Atención Ambulatoria** o **Fallecido**, el caso queda cerrado.
    - Si el destino es **Hospitalización**, **Interconsulta** o **Referencia**, el paciente pasa a la cola correspondiente con estado **Pendiente**. La derivación se completa cuando el personal del módulo receptor lo admite (asigna cama, especialidad u hospital destino).

!!! warning "Importante"
    Una atención firmada ya no se puede modificar. Revise bien los datos y, sobre todo, el **Destino** antes de firmar.
