# Seguridad

El módulo **Seguridad** permite consultar las cuentas de usuario del Portal Hospital: a qué empleado pertenecen, qué rol y perfil tienen, si están activas y qué módulos pueden usar.

**Ruta de menú:** Portal Hospital › Seguridad
**Permiso necesario:** módulo *Seguridad* habilitado en su perfil.

!!! note "Nota"
    Este módulo es **solo de consulta**. Las cuentas se crean y modifican en **SIGARH › Mantenimiento › Usuarios**, como indica la propia pantalla: "Cuentas administradas en SIGARH → Mantenimiento → Usuarios. Solo consulta desde aquí."

## ¿Quién usa este módulo?

- **Responsables de seguridad de la información y jefaturas:** verifican quién tiene acceso al sistema y con qué permisos.
- **Personal de soporte:** revisa por qué un usuario no puede entrar a un módulo (por ejemplo, porque su cuenta está inactiva o no tiene perfil).

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| **Empleados** | Buscar cuentas de usuario y ver su detalle (se explica en esta misma página). |

## Empleados

**Ruta de menú:** Portal Hospital › Seguridad › Empleados

### Vista general de la pantalla

La pantalla se titula **Seguridad · Empleados**. En la cabecera está el botón **Actualizar**.

**Tarjetas de resumen:**

| Tarjeta | Qué cuenta |
|---|---|
| **Cuentas** | Total de cuentas del Portal Hospital. |
| **Activas** | Cuentas activas. |
| **Inactivas** | Cuentas desactivadas. |
| **Sin perfil** | Cuentas que no tienen perfil asignado. |
| **Sin empleado** | Cuentas que no están vinculadas a un empleado. |

**Filtros:**

| Filtro | Descripción |
|---|---|
| **Buscar (nombre, email, DNI)** | Parte del nombre de la cuenta, del correo o del DNI del empleado. |
| **Rol** | **Todos** o uno de los roles existentes. |
| **Estado** | **Todos**, **Activo** o **Inactivo**. |

**Tabla de resultados** (encima se indica el total, por ejemplo "45 cuentas"; 20 por página):

| Columna | Qué muestra |
|---|---|
| **Empleado** | Empleado vinculado, o "— sin vincular". |
| **Cuenta** | Correo de la cuenta. |
| **Rol** | Rol de la cuenta. |
| **Perfil hospitalario** | Perfil de permisos, o "— sin perfil". |
| **Estado** | **Activo** o **Inactivo**. |
| (sin título) | Icono del ojo (Ver detalle). |

Use **Anterior** y **Siguiente** para cambiar de página. Si no hay coincidencias, aparece "Sin resultados."

### Buscar una cuenta

1. Escriba el nombre, correo o DNI en **Buscar (nombre, email, DNI)**.
2. Si lo necesita, elija un **Rol** o un **Estado**.
3. Haga clic en **Buscar**.

### Ver el detalle de una cuenta

1. Haga clic en el icono del ojo (Ver detalle) en la fila de la cuenta.
2. Debajo de la tabla se abre un panel con:
    - El nombre de la cuenta, su correo y su rol.
    - **Empleado:** el empleado vinculado, su DNI y si el empleado está activo o inactivo; o "No vinculado a ningún empleado".
    - **Perfil hospitalario:** el perfil asignado; o "No tiene perfil asignado — no puede operar módulos hasta que SIGARH le asigne uno".
    - **Módulos habilitados por el perfil:** la lista de módulos que la cuenta puede usar.
    - La fecha de creación de la cuenta (en hora UTC).
3. Haga clic en **Cerrar** para ocultar el detalle.

!!! tip "Consejo"
    Si un usuario no ve un módulo en su menú, revise aquí que su cuenta esté **Activo**, que tenga perfil y que el módulo figure en **Módulos habilitados por el perfil**. Para corregirlo, solicite el cambio al personal autorizado de SIGARH.

### Validaciones y mensajes frecuentes

- "Cuenta no encontrada en este hospital" — La cuenta ya no está disponible. Haga clic en **Actualizar**.
- "No se pudo completar la operación." — Vuelva a intentarlo.
