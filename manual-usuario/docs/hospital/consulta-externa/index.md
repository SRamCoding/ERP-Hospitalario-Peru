# Consulta Externa

El módulo **Consulta Externa** reúne el trabajo clínico de los consultorios: la confirmación de las citas, el triaje de enfermería, la atención médica con sus diagnósticos y órdenes, y el cierre (firma) de la atención por el médico responsable.

**Ruta de menú:** Portal Hospital › Consulta Externa
**Permiso necesario:** módulo *Consulta Externa* habilitado en su perfil.

## Quién lo usa

| Perfil | Qué hace en el módulo |
|---|---|
| Enfermería / triaje | Confirma las citas separadas y registra los signos vitales del paciente. |
| Médico | Registra la atención, los diagnósticos CIE-10, las órdenes (receta, laboratorio, imagen, interconsulta, referencia, hospitalización) y cierra la atención con su PIN de firma. |
| Personal de admisión y jefaturas | Consulta el calendario de programaciones y el historial de atenciones. |

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Citas por Confirmar](citas-por-confirmar.md) | Confirmar las citas separadas para que pasen a triaje. |
| [Registro de Triaje](registro-de-triaje.md) | Registrar y corregir los signos vitales de cada cita confirmada. |
| [Registro de atenciones](registro-de-atenciones.md) | Lista de pacientes por atender e historial de atenciones. |
| [Atención médica (pantalla de la atención)](atencion-medica.md) | Registro clínico completo de la consulta y cierre con firma. |
| [Órdenes clínicas de la atención](ordenes-clinicas.md) | Receta, orden de laboratorio, orden de imagen, interconsulta, referencia y hospitalización. |
| [Ficha Covid](ficha-covid.md) | Registro de pruebas Covid por paciente. |
| [Calendario Medico](calendario-medico.md) | Vista mensual de las programaciones médicas. |
| [Bandeja electronica](bandeja-electronica.md) | Tareas pendientes del médico. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Cita separada<br/>en Admisión] --> B[Citas por Confirmar<br/>Confirmar cita]
    B --> C[Registro de Triaje<br/>Guardar Triaje]
    C --> D[Registro de atenciones<br/>Atender paciente]
    D --> E[Guardar y habilitar órdenes<br/>Generar documentos]
    E --> F[Cerrar atención<br/>con PIN de firma]
    F --> G[Cita atendida<br/>Ficha PDF]
```

1. **Confirmar la cita.** En [Citas por Confirmar](citas-por-confirmar.md), enfermería confirma las citas que Admisión dejó separadas. Solo las citas confirmadas pasan a triaje.
2. **Registrar el triaje.** En [Registro de Triaje](registro-de-triaje.md) se registran pulso, presión arterial, temperatura, frecuencias y medidas. Sin triaje el médico no puede iniciar la atención.
3. **Atender al paciente.** El médico abre la cita desde [Registro de atenciones](registro-de-atenciones.md), completa antecedentes, datos clínicos, diagnósticos CIE-10 y el destino del paciente. Ver [Atención médica](atencion-medica.md).
4. **Generar las órdenes.** El médico marca las prestaciones necesarias (Farmacia, Laboratorio, Imágenes, Interconsulta), guarda y genera cada documento. Si el destino es Hospitalización o Referencia, también genera ese documento. Ver [Órdenes clínicas](ordenes-clinicas.md).
5. **Cerrar (firmar) la atención.** Con todo completo, el médico pulsa **Cerrar atención** e ingresa su PIN. La atención queda **Firmada**, ya no se puede editar y la cita pasa a atendida. Desde ese momento se puede descargar la **Ficha PDF**.

!!! warning "Importante"
    Solo puede registrar, modificar y cerrar una atención el **médico programado** para esa cita, con una cuenta médica vinculada a su ficha de empleado, colegiatura habilitada y número de CMP o colegiatura registrado. Si falta alguno de estos datos, la pantalla de la atención muestra el motivo y no permite guardar.

## Módulos relacionados

- El cierre de atenciones también puede consultarse desde [Firma Electrónica › Bandeja](../firma-electronica/bandeja.md).
