# Asignaciones

Habilita al personal responsable para cada procedimiento. Solo los empleados asignados aquí podrán ser elegidos como ejecutores al programar un procedimiento en [Atenciones](atenciones.md).

**Ruta de menú:** Portal Hospital › Procedimientos › Asignaciones
**Permiso necesario:** módulo *Procedimientos* habilitado en su perfil.

## Vista general de la pantalla

- **Cabecera:** título **Asignaciones de procedimientos**, con el texto "Habilita al personal responsable para cada procedimiento." y el botón **Actualizar**.
- **Nueva asignación:** dos listas y el botón **Asignar**.
- **Tabla** de asignaciones vigentes, ordenada por procedimiento: **Procedimiento**, **Empleado** y **Acción** (botón **Desasignar**).

## Habilitar a un empleado para un procedimiento

1. En **Nueva asignación**, elija el procedimiento en **Seleccione procedimiento** (se muestra código y nombre).
2. Elija el empleado en **Seleccione empleado** (se muestra nombre y documento).
3. Haga clic en **Asignar**. El botón solo se activa cuando ambos campos están completos.
4. Verá "Personal asignado." y la nueva fila en la tabla.

| Campo | Obligatorio | Descripción |
|---|---|---|
| Procedimiento | Sí | Procedimiento activo del catálogo del hospital. |
| Empleado | Sí | Empleado activo del hospital. |

Un mismo procedimiento puede tener varios empleados habilitados, y un empleado puede estar habilitado para varios procedimientos.

## Retirar una habilitación

1. Ubique la fila en la tabla.
2. Haga clic en **Desasignar**. Verá "Asignación retirada.".

El empleado deja de aparecer como profesional habilitado al programar ese procedimiento. Las atenciones ya programadas con él no se modifican.

## Validaciones y mensajes frecuentes

- "Este empleado ya está habilitado para este procedimiento" — la asignación ya existe.
- "Procedimiento no encontrado en el catálogo" / "Empleado no encontrado" — el registro fue eliminado o desactivado; pulse **Actualizar**.
- "Asignación no encontrada" — otra persona ya retiró la asignación.
