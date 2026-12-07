# Cambios de Turno

Registra el traspaso entre turnos del personal de nutrición: qué turno sale, qué turno entra, cuántas raciones se entregaron y las observaciones del relevo.

**Ruta de menú:** SIGARH › Nutricion › Cambios de Turno
**Permiso necesario:** módulo *Nutricion*, submódulo *Cambios de Turno*, habilitado en su perfil.

!!! note "Nota"
    Esta pantalla es solo para el personal de nutrición. Los cambios de turno del resto del personal se tramitan en SIGARH › Movimientos › Cambio de Turno.

## Vista general de la pantalla

La pantalla se titula **Cambios de Turno - Nutrición** ("Registro de cambios de turno del personal de nutrición"). Arriba a la derecha está el botón **Nuevo Cambio**.

| Columna | Contenido |
|---|---|
| **Fecha** | Día del cambio de turno. |
| **Turno Saliente** | Turno que termina. |
| **Turno Entrante** | Turno que empieza. |
| **Raciones Entregadas** | Cantidad informada (o "—"). |
| **Observaciones** | Notas del relevo (o "—"). |

Si no hay registros, verá "No hay cambios de turno registrados".

## Registrar un cambio de turno

1. Haga clic en **Nuevo Cambio**.
2. Revise la **Fecha** (por defecto, hoy).
3. Elija el **Turno Saliente** y el **Turno Entrante**.
4. Indique las **Raciones Entregadas** durante el turno saliente.
5. Escriba las **Observaciones** del relevo.
6. Haga clic en **Guardar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Fecha** | Sí | Día del cambio. |
| **Turno Saliente** | Sí | **MAÑANA** (por defecto), **TARDE** o **NOCHE**. |
| **Turno Entrante** | Sí | **MAÑANA**, **TARDE** (por defecto) o **NOCHE**. |
| **Raciones Entregadas** | No | Número igual o mayor que 0. Se escribe a mano; el sistema no lo calcula. |
| **Observaciones** | No | Texto libre. |

!!! tip "Consejo"
    Para conocer el número de raciones entregadas, consulte [Generar Reportes](generar-reportes.md) antes de registrar el cambio de turno.

## Validaciones y mensajes frecuentes

- "Error al guardar" — Inténtelo de nuevo.
- "Error al cargar los cambios de turno" — Recargue la página.
