# SIS

El módulo **SIS** reúne las tareas relacionadas con el Seguro Integral de Salud: la generación y el seguimiento del Formato Único de Atención (FUA) de las atenciones financiadas por el SIS, y la consulta de los pacientes que tienen el SIS registrado como seguro.

**Ruta de menú:** Portal Hospital › SIS
**Permiso necesario:** módulo *SIS* habilitado en su perfil.

Las pantallas muestran en la cabecera el texto **SIS · SEGURO INTEGRAL DE SALUD** y un botón **Actualizar** para recargar la información.

## Quién lo usa

- **Personal de la unidad de seguros / SIS**: genera los FUA, registra su envío y su resultado (observado o pagado).
- **Admisión y facturación**: consultan qué pacientes figuran como afiliados al SIS.

## Submódulos

| Opción del menú | Para qué sirve | Página del manual |
|---|---|---|
| **Formato FUA** | Generar el FUA de las atenciones SIS, descargarlo en PDF y llevar su estado. | [Formato FUA](formato-fua.md) |
| **Afiliaciones SIS** | Consultar los pacientes con seguro SIS registrado en Admisión. | [Afiliaciones SIS](afiliaciones-sis.md) |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Admisión registra<br/>seguro SIS] --> B[Cita o emergencia<br/>financiada por SIS]
    B --> C[Médico firma<br/>la atención]
    C --> D[Formato FUA<br/>Generar FUA]
    D --> E[Marcar enviado]
    E --> F{Resultado}
    F -->|Observado| G[Corregir y<br/>Marcar enviado]
    G --> F
    F -->|Pagado| H[FUA cerrado]
```

1. Admisión registra el seguro SIS del paciente (vea [Afiliaciones SIS](afiliaciones-sis.md)).
2. La cita de consulta externa o la admisión de emergencia se registra con la fuente de financiamiento SIS.
3. El médico registra y **firma** la atención.
4. La atención aparece en **Formato FUA**, en la lista de atenciones pendientes. El personal SIS hace clic en **Generar FUA**.
5. El FUA se descarga en PDF y se envía. Luego se marca como **enviado**.
6. Según la respuesta, se marca como **observado** (con motivo) o **pagado**. Un FUA observado puede volver a enviarse.
