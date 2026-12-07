# Sesiones M. Física

Pantalla de trabajo diario del servicio: crea las programaciones (turnos con cupos), reserva cupos para los pacientes y registra si la sesión fue atendida.

**Ruta de menú:** Portal Hospital › Medicina Fisica › Sesiones M. Física
**Permiso necesario:** módulo *Medicina Fisica* habilitado en su perfil.

## Vista general de la pantalla

- **Nueva programación:** formulario para crear un turno.
- Campo **Fecha** (por defecto, hoy): al cambiarlo se cargan las programaciones de esa fecha.
- Un recuadro por cada programación de la fecha, con:
    - Programa, tecnólogo, turno y horario, y los cupos usados ("2/4 cupos usados").
    - Etiqueta de estado (**activo** o **bloqueado**).
    - Controles de reserva: **ID de paciente**, lista de horas disponibles y botón **Reservar**.
    - Tabla de sesiones: **Hora**, **Paciente**, **Estado**, **EVA dolor** y botones **Atendida** / **No asistió** para las sesiones programadas.

Si no hay programaciones, verá "Sin programaciones para esta fecha.".

## Crear una programación

1. Complete el formulario **Nueva programación**:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Programa** | Sí | Programa de terapia. |
| **Tecnólogo** | Sí | Solo aparecen los tecnólogos asignados al programa elegido. |
| **Fecha** | Sí | Por defecto, hoy. |
| **Turno** | Sí | **Mañana**, **Tarde** o **Noche**. |
| **Hora inicio** | Sí | Inicio del horario. |
| **Hora fin** | Sí | Fin del horario. |

2. Haga clic en **Crear**. Verá "Programación creada.".

El número de cupos se calcula dividiendo el horario entre la duración de sesión del programa. Si no hay programas configurados, el botón está desactivado y se muestra "Configure primero un programa en la pestaña Programas.".

## Reservar un cupo para un paciente

1. En el recuadro de la programación, escriba el **ID de paciente** (identificador interno del paciente en el sistema).
2. Elija la hora del cupo en la lista.
3. Haga clic en **Reservar**. Verá "Sesión reservada.".

La hora de fin de la sesión se calcula automáticamente según la duración del programa. El botón **Reservar** está desactivado si la programación está bloqueada.

!!! warning "Importante"
    En esta versión, el paciente se indica mediante su identificador interno del sistema, no con un buscador.

## Registrar la atención de una sesión

En la tabla de sesiones, para cada sesión en estado **programada**:

- **Atendida**:
    1. Haga clic en **Atendida**.
    2. Escriba la **Escala de dolor EVA (0-10, opcional)** y haga clic en **Aceptar**.
    3. Escriba las **Actividades realizadas (opcional)** y haga clic en **Aceptar**.
    4. Verá "Sesión actualizada." y el valor EVA en la columna **EVA dolor**.
- **No asistió**: haga clic en el botón. El estado pasa a **no_asistio**.

## Estados

| Estado de la sesión | Significado |
|---|---|
| **programada** | Cupo reservado, pendiente de atención. |
| **atendida** | El paciente recibió la sesión. |
| **no_asistio** | El paciente no se presentó. |
| **cancelada** | Sesión cancelada; libera el cupo. |

| Estado de la programación | Significado |
|---|---|
| **activo** | Acepta reservas. |
| **bloqueado** | No acepta reservas. Ver [Bloqueo de Programación](bloqueo-programacion.md). |

## Validaciones y mensajes frecuentes

- "El tecnólogo no está habilitado para este programa".
- "La programación está en estado '…', no se pueden agendar sesiones" — la programación está bloqueada.
- "Ese cupo ya está ocupado" — elija otra hora.
- "La hora indicada no corresponde a un cupo válido de esta programación".
- "Paciente no encontrado" — revise el identificador.
- "escala_dolor_eva debe estar entre 0 y 10".
- "La sesión ya está en estado '…'".
