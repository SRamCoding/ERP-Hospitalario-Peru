# Sesiones

Programación y registro de las sesiones de hemodiálisis de los pacientes activos del programa.

**Ruta de menú:** Portal Hospital › Hemodialisis › Sesiones
**Permiso necesario:** módulo *Hemodialisis* habilitado en su perfil.

## Vista general de la pantalla

- **Programar sesión:** formulario de registro.
- **Búsqueda:** campos **Fecha** y **Estado** (**Todos**, **programada**, **en_curso**, **completada**, **suspendida**, **no_asistio**) y botón **Buscar**.
- **Tabla** (con el total de sesiones), de la fecha más reciente a la más antigua:

| Columna | Contenido |
|---|---|
| **Fecha** | Fecha de la sesión. |
| **Paciente** | Nombre y DNI. |
| **Turno** | MAÑANA, TARDE o NOCHE. |
| **Peso pre/post** | Peso antes y después de la sesión, en kg. |
| **UF (L)** | Ultrafiltración en litros. |
| **Complicaciones** | Texto registrado al completar. |
| **Estado** | Estado de la sesión. |
| (acciones) | **Iniciar**, **No asistió**, **Completar**, **Suspender**, según el estado. |

## Programar una sesión

1. Complete el formulario **Programar sesión**:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Paciente del programa** | Sí | Solo se listan pacientes en estado activo. |
| **Turno** | Sí | **Mañana** (por defecto), **Tarde** o **Noche**. |
| **N.° de máquina** | No | Máquina de diálisis asignada. |
| **Hora de inicio** | No | Hora. |
| **Peso pre-sesión (kg)** | No | Admite un decimal. |
| **PA sistólica pre** | No | Presión arterial sistólica antes de la sesión. |
| **PA diastólica pre** | No | Presión arterial diastólica antes de la sesión. |
| **Con heparinización** | No | Casilla marcada por defecto. |

2. Haga clic en **Programar**. Verá "Sesión programada.".

La sesión se registra con la fecha del día y queda en estado **programada**. Si no hay pacientes activos, el botón está desactivado y se muestra "Inscriba primero pacientes activos en Hemodialis.".

## Iniciar una sesión

Haga clic en **Iniciar** en la fila de la sesión programada. Verá "Sesión actualizada." y el estado pasa a **en_curso**.

## Completar una sesión

1. Haga clic en **Completar** en la fila de la sesión en curso.
2. Escriba el **Peso post-sesión (kg)** y haga clic en **Aceptar**.
3. Escriba las **Complicaciones** (deje vacío si no hubo ninguna) y haga clic en **Aceptar**.
4. Verá "Sesión completada.".

Si la sesión tiene peso pre-sesión, el sistema calcula la ultrafiltración (**UF (L)**) como la diferencia entre el peso pre y el peso post.

!!! tip "Consejo"
    Registre el **Peso pre-sesión** al programar la sesión; de lo contrario el sistema no podrá calcular la ultrafiltración.

## Registrar inasistencia o suspender

- **No asistió**: disponible en sesiones programadas. El estado pasa a **no_asistio**.
- **Suspender**: disponible en sesiones programadas o en curso. El estado pasa a **suspendida**.

## Estados de la sesión

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **programada** | Sesión registrada, aún no iniciada. | **Iniciar**, **No asistió**, **Suspender**. |
| **en_curso** | El paciente está en diálisis. | **Completar**, **Suspender**. |
| **completada** | Sesión terminada con peso post registrado. | Solo consulta. |
| **suspendida** | Sesión interrumpida o anulada. | Solo consulta. |
| **no_asistio** | El paciente no se presentó. | Solo consulta. |

## Validaciones y mensajes frecuentes

- "Solo se pueden programar sesiones para pacientes activos en el programa".
- "No se puede pasar de '…' a '…'" — la sesión ya cambió de estado; recargue con **Buscar**.
- "Sesión no encontrada".
