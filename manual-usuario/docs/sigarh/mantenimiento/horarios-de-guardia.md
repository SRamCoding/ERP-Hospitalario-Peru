# Horarios de Guardia

Definen las franjas horarias de las guardias: hora de inicio, hora de fin y horas totales (por ejemplo, Guardia Diurna 12 h de 07:00 a 19:00).

**Ruta de menú:** Portal SIGARH › Mantenimiento › Horarios de Guardia
**Permiso necesario:** submódulo *Horarios de Guardia* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Horarios de Guardia** («Horarios de guardia del hospital»).

- **Botón de cabecera**: **Nuevo Horario**.
- **Tarjetas de resumen**: **Total Horarios**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar horario por nombre...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Inicio**, **Fin**, **Horas**, **Estado** y **Acciones** (Editar / Eliminar).

## Crear un horario

1. Haga clic en **Nuevo Horario**. Se abre **Crear Horario de Guardia**. El formulario viene con 07:00 a 19:00 (12 horas).
2. Escriba el **Nombre**.
3. Elija el **Tipo de Guardia**. Si ese tipo tiene horas definidas, el sistema completa **Horas Totales** y calcula la **Hora Fin** a partir de la **Hora Inicio**.
4. Ajuste la **Hora Inicio** (y la **Hora Fin** si es necesario). Las **Horas Totales** se recalculan solas.
5. Haga clic en **Crear Horario**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Guardia Diurna 12h», «Guardia Nocturna». |
| **Tipo de Guardia** | No | Un [tipo de guardia](tipos-de-guardia.md) activo, o **Sin tipo**. |
| **Horas Totales** | — | Se calcula a partir de la hora de inicio y la de fin. El valor definitivo lo calcula el sistema al guardar. |
| **Hora Inicio** | Sí | Hora en formato de 24 horas. |
| **Hora Fin** | Sí | Hora en formato de 24 horas. Si es menor que la de inicio, se entiende que la guardia termina al día siguiente (por ejemplo, 19:00 a 07:00 = 12 horas). |
| **Horario Activo** | — | Estado. Los horarios inactivos no se pueden asignar. |

!!! note "Guardias de 24 horas"
    La hora de inicio y la de fin no pueden ser iguales. Para jornadas de 24 horas, divídalas en dos horarios.

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Horario Activo**.
3. Haga clic en **Guardar Cambios**.

Si el horario ya se usa en otros registros, sus datos no pueden cambiarse.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si el horario no se usa.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "La hora de inicio es requerida" — indique la **Hora Inicio**.
- "Inicio y fin deben ser distintos; divida las jornadas de 24 horas" — la hora de inicio y la de fin son iguales.
- "Ya existe un registro con ese nombre" — use otro nombre.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el horario está en uso.

## Consejos

Elija primero el tipo de guardia: la hora de fin y las horas totales se completan automáticamente.
