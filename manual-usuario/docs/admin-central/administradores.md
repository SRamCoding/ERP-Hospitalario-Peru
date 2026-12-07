# Administradores

Aquí se gestionan las cuentas que pueden entrar al portal Admin Central: se crean, se editan, se activan o desactivan y se eliminan. También se puede dar a una cuenta acceso de **solo lectura (Auditor)**.

**Ruta de menú:** Admin Central › Administración global › Administradores
**Permiso necesario:** cuenta del panel Admin Central. Para crear, editar, activar/desactivar o eliminar se necesita una cuenta **sin** acceso de solo lectura.

## Vista general de la pantalla

La cabecera muestra el título **Administradores** ("Administradores del panel ERP") y el botón **Nuevo Usuario**.

Indicadores: **Total Usuarios**, **Activos**, **Inactivos** y **Roles Diferentes**.

### Filtros

- **Buscar por nombre o email...**: filtra mientras escribe.
- Botones **Todos**, **Activos** e **Inactivos**, con su cantidad.
- **Limpiar**: quita todos los filtros (aparece solo si hay alguno aplicado).

### Tabla

| Columna | Contenido |
|---|---|
| **Usuario** | Iniciales, nombre y correo. |
| **Rol** | Siempre **Administrativo** para estas cuentas. |
| **Panel** | **Admin ERP**. Si la cuenta es de solo lectura, se añade la etiqueta **Solo lectura**. |
| **Estado** | **Activo** o **Inactivo**. |
| **Creado** | Fecha de creación. |
| **Acciones** | Lápiz (**Editar usuario**), ojo/ojo tachado (**Activar**/**Desactivar**) y papelera (**Eliminar usuario**). |

La tabla muestra 20 cuentas por página; use las flechas del pie para cambiar de página.

!!! note "Nota"
    La cuenta administradora principal (fundacional) del sistema no aparece en este listado. Por eso, si solo existe esa cuenta, verá "No hay administradores adicionales".

## Crear un administrador

1. Haga clic en **Nuevo Usuario**. Se abre **Crear Nuevo Usuario** ("Administradores del panel ERP").
2. Complete los campos de la tarjeta **Datos del Usuario**.
3. Pulse **Crear Usuario**. Para salir sin guardar, pulse **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre Completo** | Sí | Nombre de la persona. |
| **Correo Electrónico** | Sí | Se usa como identificador de acceso. No puede repetirse. |
| **Contraseña** | Sí | Debe cumplir: **8+ caracteres**, **Minúscula**, **Mayúscula**, **Número** y **Carácter especial**. |
| **Confirmar Contraseña** | Sí | Repita la contraseña. |
| **Rol** | Sí | Deje **Administrativo**: las cuentas del panel Admin siempre deben tener ese rol. |
| **Panel** | — | Fijo en **Admin ERP**. |
| **Usuario Activo** | — | Interruptor. Las cuentas inactivas no pueden iniciar sesión. |
| **Acceso de solo lectura (Auditor)** | — | Interruptor. Si se activa, la cuenta puede consultar y exportar todo el panel, pero no crear, editar, desactivar ni eliminar nada. |

Al crear la cuenta se genera la notificación "Cuenta admin creada: ...".

## Editar un administrador

1. En la tabla, pulse el lápiz (**Editar usuario**) de la cuenta.
2. Modifique los datos necesarios. Los campos son los mismos que al crear, con estas diferencias:
    - **Nueva Contraseña** y **Confirmar Contraseña** son opcionales: déjelos vacíos para no cambiar la contraseña.
3. Pulse **Guardar Cambios**.

En el panel lateral se ve un resumen con **Nombre**, **Correo**, **Rol**, **Panel** y **Estado**.

Los cambios de rol o panel se aplican de inmediato.

## Activar o desactivar un administrador

- Desde la tabla: pulse el icono del ojo (**Activar**) o del ojo tachado (**Desactivar**).
- Desde la edición: cambie el interruptor **Usuario Activo** y pulse **Guardar Cambios**.

## Eliminar un administrador

1. Pulse la papelera (**Eliminar usuario**) en la tabla, o el botón **Eliminar** en la pantalla de edición.
2. En la ventana **Confirmar Eliminación**, pulse **Eliminar** para confirmar o **Cancelar** para volver.

!!! warning "Importante"
    La eliminación no se puede deshacer.

## Restricciones de seguridad

El sistema impide dejar el portal sin administradores. Por eso:

- No puede desactivar ni eliminar su propia cuenta.
- La cuenta administradora fundacional no se puede desactivar, eliminar, volver de solo lectura ni cambiar de panel o rol.
- No puede desactivar, eliminar ni quitar el rol al último administrador activo.
- No puede volver de solo lectura al último administrador con permiso de escritura.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" / "El correo es requerido" / "La contraseña es requerida" / "El rol es requerido" — complete el campo indicado.
- "La contraseña no cumple los requisitos mínimos" — revise la lista de requisitos debajo del campo.
- "Las contraseñas no coinciden" — repita exactamente la misma contraseña.
- "Ya existe un usuario con el correo ..." — use otro correo.
- "Las cuentas del panel admin deben tener el rol 'administrador'" — seleccione el rol **Administrativo**.
- "No puedes desactivar tu propia cuenta" / "No puedes eliminar tu propia cuenta" — pida a otro administrador que lo haga.
- "No puedes desactivar al último administrador activo" / "No puedes eliminar al último administrador activo" — cree o active otro administrador antes.
- "La cuenta administradora fundacional no se puede desactivar" / "... no se puede eliminar" — esta cuenta está protegida.
- "No puedes volver de solo lectura al último administrador con permiso de escritura" — debe quedar al menos un administrador que pueda hacer cambios.
- "Tu cuenta tiene acceso de solo lectura -- no puedes realizar esta acción" — su cuenta es de tipo Auditor; pida el cambio a un administrador con permiso de escritura.
