# Medicina Fisica

El módulo **Medicina Fisica** organiza la atención de Medicina Física y Rehabilitación: define los programas de terapia, asigna tecnólogos a cada programa, crea las programaciones diarias (turnos con cupos), reserva sesiones para los pacientes y registra su atención.

**Ruta de menú:** Portal Hospital › Medicina Fisica
**Permiso necesario:** módulo *Medicina Fisica* habilitado en su perfil.

## Quién lo usa

- **Jefatura o coordinación del servicio:** configura programas, asigna tecnólogos, crea programaciones, las bloquea y reprograma sesiones.
- **Tecnólogos médicos y personal de admisión del servicio:** reservan cupos y registran si la sesión fue atendida.

## Submódulos

| Opción de menú | Para qué sirve |
|---|---|
| [Programas](programas.md) | Crear los programas de terapia y activarlos o desactivarlos. |
| [Tecnologo por Programa](tecnologo-por-programa.md) | Asignar o quitar tecnólogos de cada programa. |
| [Sesiones M. Física](sesiones-m-fisica.md) | Crear programaciones por fecha y turno, reservar cupos y registrar la atención. |
| [Tablero Control](tablero-control.md) | Resumen diario de cupos y sesiones por estado. |
| [Reprogramaciones Bloque](reprogramaciones-bloque.md) | Mover varias sesiones a otra programación de una sola vez. |
| [Bloqueo de Programación](bloqueo-programacion.md) | Bloquear o desbloquear una programación para que no reciba reservas. |

## Conceptos

- **Programa:** tipo de terapia (por ejemplo, Fisioterapia o Terapia Ocupacional) con una duración de sesión.
- **Programación:** un turno concreto de un programa, en una fecha, con un tecnólogo y un horario (hora de inicio y fin).
- **Cupo:** cada intervalo dentro del horario de la programación. Su tamaño es la duración de sesión del programa. Por ejemplo, de 08:00 a 10:00 con sesiones de 30 minutos hay 4 cupos (08:00, 08:30, 09:00, 09:30).
- **Sesión:** la reserva de un cupo para un paciente.

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Programas:<br/>crear programa] --> B[Tecnologo por Programa:<br/>asignar tecnólogo]
    B --> C[Sesiones M. Física:<br/>crear programación]
    C --> D[Reservar cupo<br/>para el paciente]
    D --> E[Atendida / No asistió]
```

1. Cree el programa en **Programas**.
2. Asigne uno o más tecnólogos en **Tecnologo por Programa**.
3. En **Sesiones M. Física**, cree la programación del día (programa, tecnólogo, fecha, turno, horario).
4. Reserve los cupos para los pacientes.
5. Al terminar cada sesión, márquela como **Atendida** (con escala de dolor y actividades) o **No asistió**.
6. Use el **Tablero Control** para ver la ocupación del día, y **Bloqueo de Programación** o **Reprogramaciones Bloque** ante imprevistos.
