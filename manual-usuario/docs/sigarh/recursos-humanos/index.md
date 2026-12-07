# Recursos Humanos

El módulo **Recursos Humanos** de SIGARH reúne el registro del personal del hospital (la ficha o legajo de cada empleado) y el control diario de su asistencia: feriados, tolerancias de tardanza, marcaciones de entrada y salida, y las justificaciones de inasistencias.

**Ruta de menú:** Portal SIGARH › Recursos Humanos
**Permiso necesario:** módulo *Recursos Humanos* habilitado en su perfil. Si su perfil solo tiene algunos submódulos, el menú muestra únicamente esos.

## ¿Quién lo usa?

- **Personal de la Oficina de Recursos Humanos**: registra y actualiza las fichas de los empleados, configura feriados, tolerancias y motivos de justificación.
- **Responsables de control de asistencia**: registran la asistencia diaria y revisan las justificaciones.
- **Jefaturas** que revisan y aprueban o rechazan justificaciones de su personal.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Empleados](empleados.md) | Registrar y mantener la ficha (legajo) de cada trabajador. |
| [Especialidades](especialidades.md) | Definir la cartera de especialidades y subespecialidades del hospital. |
| [Dias Feriados](dias-feriados.md) | Registrar el calendario de feriados del hospital. |
| [Registro de Asistencia](registro-de-asistencia.md) | Registrar la entrada, salida y estado diario del personal; calcular tardanzas. |
| [Tolerancias](tolerancias.md) | Definir los minutos de tolerancia de tardanza por dependencia y grupo ocupacional. |
| [Motivos de Justificacion](motivos-de-justificacion.md) | Mantener el catálogo de motivos para justificar ausencias. |
| [Justificaciones e Inasistencias](justificaciones-e-inasistencias.md) | Registrar, aprobar o rechazar justificaciones de ausencias y permisos. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Configurar catálogos<br/>Especialidades, Feriados,<br/>Tolerancias, Motivos] --> B[Registrar empleados<br/>con su ficha completa]
    B --> C[Registrar asistencia<br/>diaria]
    C --> D[Registrar justificación<br/>de una ausencia]
    D --> E{Revisión}
    E -- Aprobar --> F[La asistencia del período<br/>queda como Justificado]
    E -- Rechazar --> G[Se guarda con el<br/>motivo del rechazo]
```

1. Antes de empezar, verifique que existan los catálogos que se configuran en **Mantenimiento** (tipos de trabajador, grupos ocupacionales, departamentos, servicios, dependencias, horarios de guardia). Las listas desplegables de este módulo se llenan con ellos.
2. Configure las [Especialidades](especialidades.md), los [Dias Feriados](dias-feriados.md), las [Tolerancias](tolerancias.md) y los [Motivos de Justificacion](motivos-de-justificacion.md).
3. Registre a cada trabajador en [Empleados](empleados.md). Complete con cuidado la clasificación laboral: de ella dependen la tolerancia que se le aplica, la categoría de rol de turno en la que puede programarse y, en el caso de médicos, si su rol puede enviarse a revisión.
4. Registre la asistencia diaria en [Registro de Asistencia](registro-de-asistencia.md). El sistema calcula la tardanza restando la tolerancia configurada.
5. Cuando un trabajador falta con sustento, registre la justificación en [Justificaciones e Inasistencias](justificaciones-e-inasistencias.md). Al aprobarla, la asistencia de esos días se marca automáticamente como **Justificado**.

!!! tip "Consejo"
    Las licencias, vacaciones, cambios de turno y papeletas de salida se tramitan en el módulo [Movimientos](../movimientos/index.md). Al aprobarse, también actualizan el Registro de Asistencia.
