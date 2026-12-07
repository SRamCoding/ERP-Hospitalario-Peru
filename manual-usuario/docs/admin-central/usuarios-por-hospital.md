# Usuarios por hospital

Esta pantalla reúne en una sola lista las cuentas de usuario de todos los hospitales: las del Portal Hospital y las de SIGARH. Desde aquí se pueden consultar, crear cuentas del Portal Hospital, activarlas o desactivarlas y eliminarlas.

**Ruta de menú:** Admin Central › Administración global › Usuarios por hospital
**Permiso necesario:** cuenta del panel Admin Central. Para crear, activar/desactivar o eliminar se necesita una cuenta **sin** acceso de solo lectura.

## Vista general de la pantalla

La cabecera muestra el título **Usuarios por Hospital** ("Usuarios asignados a hospitales") y el botón **Nuevo Usuario**.

Indicadores: **Total Usuarios**, **Activos**, **Inactivos** y **Roles Diferentes**. Si se filtra por un hospital, los indicadores se refieren solo a ese hospital.

### Filtros

- **Buscar por nombre o email...**: filtra mientras escribe.
- Botones **Todos**, **Activos** e **Inactivos**, con su cantidad.
- Lista **Todos los hospitales**: elija un hospital para ver solo sus cuentas.
- **Limpiar**: quita todos los filtros.

### Tabla

| Columna | Contenido |
|---|---|
| **Usuario** | Iniciales, nombre y correo. |
| **Hospital** | Hospital al que pertenece la cuenta. |
| **Rol** | Rol de la cuenta: **Administrativo**, **Médico**, **Enfermera**, **Farmacéutico**, **Laboratorista**, **Cajero**, **Imagenólogo**, **Archivo clínico** o **SIGARH** (en cuentas SIGARH se muestra el rol de su perfil). |
| **Panel** | **Hospitalario** (Portal Hospital) o **SIGARH**. |
| **Estado** | **Activo** o **Inactivo**. |
| **Creado** | Fecha de creación. |
| **Acciones** | Ojo (**Ver usuario**), ojo/ojo tachado (**Activar**/**Desactivar**) y papelera (**Eliminar usuario**). |

La tabla muestra 20 cuentas por página; use las flechas del pie para cambiar de página.

!!! warning "Importante"
    Si aparece el aviso **Lista incompleta: No se pudo consultar: ... La lista está incompleta.**, uno o más hospitales no respondieron. Las cuentas de esos hospitales no figuran en la tabla ni en los totales. Vuelva a intentarlo más tarde.

## Crear una cuenta del Portal Hospital

1. Haga clic en **Nuevo Usuario**. Se abre **Crear Nuevo Usuario** ("Usuarios para hospitales").
2. Complete la tarjeta **Datos del Usuario**.
3. Pulse **Crear Usuario**. Para salir sin guardar, pulse **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre Completo** | Sí | Nombre de la persona. |
| **Correo Electrónico** | Sí | Se usa como identificador de acceso. No puede repetirse dentro del mismo hospital. |
| **Contraseña** | Sí | Debe cumplir: **8+ caracteres**, **Minúscula**, **Mayúscula**, **Número** y **Carácter especial**. |
| **Confirmar Contraseña** | Sí | Repita la contraseña. |
| **Rol** | Sí | **Administrativo**, **Médico**, **Enfermera**, **Farmacéutico**, **Laboratorista**, **Cajero**, **Imagenólogo**, **Archivo clínico** o **SIGARH**. |
| **Panel** | — | Fijo en **Panel Hospitalario**. |
| **Hospital** | Sí | Hospital al que pertenecerá la cuenta. Debe ser un hospital activo y ya aprovisionado. Aunque la lista ofrece **Sin hospital**, el sistema rechaza la cuenta si no se elige uno. |
| **Empleado vinculado a la cuenta** | No | Se habilita al elegir el hospital. Lista los empleados activos de ese hospital. Una cuenta con rol **Médico** requiere este vínculo para cerrar sus atenciones. |
| **Usuario Activo** | — | Interruptor. Las cuentas inactivas no pueden iniciar sesión. |

!!! note "Nota"
    Las cuentas de SIGARH no se crean aquí: se crean desde SIGARH › Mantenimiento › Usuarios del hospital correspondiente, donde se les asigna su perfil y rol.

## Ver una cuenta

Pulse el ojo (**Ver usuario**) de la fila. Las cuentas del Portal Hospital y de SIGARH se muestran en modo consulta, con el aviso **Esta es una cuenta del panel hospitalario**: el usuario, la contraseña, el rol y el perfil se gestionan desde SIGARH › Mantenimiento › Usuarios del hospital correspondiente.

Desde esta pantalla puede:

- Pulsar **Desactivar** o **Activar** para cambiar el estado de la cuenta.
- Pulsar **Eliminar** para borrarla (vea abajo).

El panel lateral muestra un resumen con **Nombre**, **Correo**, **Rol**, **Panel** y **Estado**.

## Activar o desactivar una cuenta

Pulse el icono del ojo (**Activar**) o del ojo tachado (**Desactivar**) en la fila de la cuenta, o el botón equivalente en la pantalla de consulta. El cambio es inmediato. Los usuarios inactivos no pueden iniciar sesión.

## Eliminar una cuenta

1. Pulse la papelera (**Eliminar usuario**) en la tabla, o **Eliminar** en la pantalla de consulta.
2. En la ventana **Confirmar Eliminación**, pulse **Eliminar** para confirmar o **Cancelar** para volver.

!!! warning "Importante"
    La eliminación no se puede deshacer. El sistema no permite desactivar ni eliminar al último administrador activo de un hospital.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" / "El correo es requerido" / "La contraseña es requerida" / "El rol es requerido" — complete el campo indicado.
- "La contraseña no cumple los requisitos mínimos" — revise la lista de requisitos debajo del campo.
- "Las contraseñas no coinciden" — repita exactamente la misma contraseña.
- "Seleccione un hospital activo con base de datos" — elija un hospital que esté **Activo** y cuyo aprovisionamiento haya terminado.
- "El correo ya existe en este hospital" — use otro correo.
- "El empleado no pertenece a este hospital o no está activo." — elija otro empleado de la lista.
- "No se pudieron cargar los empleados." — no se pudo obtener la lista de empleados del hospital; inténtelo de nuevo.
- "Las cuentas del panel hospitalario se editan desde SIGARH → Mantenimiento → Usuarios de ese hospital. Desde Admin solo puedes activarla/desactivarla o eliminarla." — use SIGARH para modificar los datos de la cuenta.
- "No puedes desactivar al último administrador activo" / "No puedes eliminar al último administrador activo" — el hospital debe conservar al menos un administrador activo.
