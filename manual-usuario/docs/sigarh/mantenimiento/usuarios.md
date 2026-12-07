# Usuarios

Aquí se crean y administran las cuentas con las que el personal ingresa al sistema, tanto al portal **SIGARH** como al **Portal Hospital** (panel hospitalario). Cada usuario recibe un [Perfil de Usuario](perfiles-de-usuario.md), y de ese perfil (y de su [Rol del Sistema](roles-del-sistema.md)) salen sus módulos y permisos.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Usuarios
**Permiso necesario:** submódulo *Usuarios* del módulo *Mantenimiento* para ver la lista. Para crear, editar o desactivar, además, el permiso de acción **Administrar Seguridad** en su propio rol.

!!! info "Antes de empezar"
    Debe existir un **Perfil de Usuario activo** para el tipo de cuenta que va a crear. Si no existe, créelo primero. Vea [Cómo dar acceso a un usuario](index.md#como-dar-acceso-a-un-usuario).

## Vista general de la pantalla

La pantalla se titula **Usuarios** («Cuentas de SIGARH y del panel hospitalario»). Arriba aparece el recuadro informativo **Roles → Perfiles → Usuarios**.

- **Botón de cabecera**: **Nuevo Usuario**. Aparece deshabilitado si usted no tiene el permiso **Administrar Seguridad** («Necesitas el permiso Administrar Seguridad para crear usuarios»).
- **Tarjetas de resumen**: **Total Usuarios**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar usuario por nombre o correo...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Usuario** | Iniciales, nombre de usuario (login) y una etiqueta con el portal de la cuenta: **SIGARH** u **Hospitalario**. |
| **Email** | Correo electrónico de la cuenta. |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | El icono del lápiz (**Editar**) y el de la papelera (**Eliminar**). Ambos se deshabilitan sin el permiso **Administrar Seguridad**. |

Al pie se indica «Mostrando ... de ... usuarios» y, si hay más, el botón **Cargar más**.

## Crear un usuario

1. Haga clic en **Nuevo Usuario**. Se abre la pantalla **Crear Usuario** («Crea una cuenta para SIGARH o el panel hospitalario»).
2. Complete la tarjeta **Datos del Usuario** (vea la tabla).
3. Elija el **Perfil**. El recuadro **Perfil asignado** muestra el perfil elegido.
4. Defina la **Contraseña** (vea [Contraseña](#contrasena)).
5. Deje encendido **Usuario Activo**.
6. Haga clic en **Crear Usuario**, o en **Crear y otro** para seguir registrando. **Cancelar** vuelve a la lista.
7. Entregue al usuario su login y contraseña por un canal seguro.

En el panel lateral, el **Resumen** muestra el usuario, el correo, el perfil y el estado.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Usuario (login)** | Sí | Nombre con el que la persona ingresa, por ejemplo `jperez`. Entre 3 y 100 caracteres; solo letras, números, punto (.), guion (-) y guion bajo (_), sin espacios. Se guarda en minúsculas. |
| **Correo electrónico** | Sí | Por ejemplo `usuario@hospital.pe`. Debe tener formato de correo válido. Se guarda en minúsculas. |
| **Empleado vinculado** | Depende | Lista de empleados activos del hospital, o **Sin vincular**. «Para una cuenta médica debes elegir el empleado que tiene la programación aprobada.» Vea [Cuándo vincular un empleado](#cuando-vincular-un-empleado). |
| **Perfil** | Sí | Lista de perfiles **activos**, cada uno con su portal entre paréntesis, por ejemplo «Enfermería UCI (Hospitalario)». «El rol y los módulos se toman del perfil seleccionado.» |
| **Contraseña** | Sí | Contraseña inicial de la cuenta. |
| **Usuario Activo** | — | Interruptor de estado. Los usuarios inactivos no pueden iniciar sesión. |

!!! note "¿SIGARH u Hospitalario?"
    No hay un campo para elegir el portal: la cuenta se crea en el portal del **perfil** elegido. Un perfil «(SIGARH)» crea una cuenta para el portal SIGARH; un perfil «(Hospitalario)» crea una cuenta para el Portal Hospital, con el tipo de cuenta (Médico, Enfermería, Cajero, etc.) que indica su rol.

### Contraseña

Debajo del campo **Contraseña** hay una lista de verificación que se marca a medida que escribe:

- **8+ caracteres**
- **Minúscula**
- **Mayúscula**
- **Número**
- **Carácter especial**

Además, la contraseña **no puede ser igual al usuario ni al correo**.

Opciones del campo:

- **Generar contraseña segura**: crea una contraseña aleatoria de 16 caracteres que cumple todos los requisitos y la deja visible.
- **Mostrar** / **Ocultar**: muestra u oculta lo que escribió.

!!! warning "Importante"
    Copie la contraseña **antes de guardar**: «Compártela con el usuario por un canal seguro; no vuelve a mostrarse.»
    Aunque el panel lateral menciona 12 caracteres, el sistema exige como mínimo 8 (y como máximo 72).

### Cuándo vincular un empleado

El **Empleado vinculado** une la cuenta con la ficha del trabajador en [Recursos Humanos › Empleados](../recursos-humanos/empleados.md). Es obligatorio en estos casos:

| Caso | Qué exige el sistema |
|---|---|
| El rol del perfil tiene **Grupos ocupacionales permitidos** | Un empleado que pertenezca a uno de esos grupos. |
| Cuenta hospitalaria de tipo **Médico** | Un empleado con la profesión Médico Cirujano. |
| Cuenta hospitalaria de tipo **Enfermería** | Un empleado con la profesión Enfermería. |

Para los demás casos es opcional, aunque recomendable.

## Editar un usuario

1. En la lista, haga clic en el icono del lápiz (**Editar**).
2. Se abre la pantalla con el login como título y el correo como subtítulo.
3. Modifique **Usuario (login)**, **Correo electronico**, **Empleado vinculado**, **Perfil** o el estado.
4. Haga clic en **Guardar Cambios**.

En las cuentas de SIGARH, si cambia el login, el correo, la contraseña, el perfil, el empleado o el estado, las sesiones abiertas de esa persona se cierran y deberá volver a ingresar.

## Restablecer la contraseña de un usuario

No existe un botón aparte de restablecimiento: la contraseña se cambia desde la edición del usuario.

1. Abra el usuario con el icono del lápiz (**Editar**).
2. Escriba la nueva clave en el campo **Nueva contrasena** («Dejar vacio para no cambiar»). Al escribir aparece la misma lista de verificación (8+ caracteres, minúscula, mayúscula, número y carácter especial).
3. Haga clic en **Guardar Cambios**.
4. Entregue la nueva contraseña al usuario por un canal seguro.

Si deja el campo vacío, la contraseña actual no se modifica. En la edición no están los botones **Generar contraseña segura** ni **Mostrar**.

## Activar o desactivar un usuario

1. Abra el usuario con el icono del lápiz (**Editar**).
2. Encienda o apague el interruptor **Usuario Activo**.
3. Haga clic en **Guardar Cambios**.

Un usuario inactivo no puede iniciar sesión. Puede reactivarlo en cualquier momento de la misma forma.

### ¿Y el botón Eliminar?

Al hacer clic en el icono de la papelera se abre la ventana **Confirmar Eliminacion** («Estas seguro de eliminar al usuario ...? Esta accion no se puede deshacer.») con los botones **Cancelar** y **Eliminar**. Sin embargo, las cuentas **no se borran**:

- **Cuentas Hospitalario**: la cuenta queda **desactivada**. Volverá a aparecer en el filtro **Inactivos** y puede reactivarla.
- **Cuentas SIGARH**: el sistema responde «Las cuentas y permisos se desactivan; no se eliminan para conservar auditoría». Use el interruptor **Usuario Activo**.

## Su propia cuenta

No puede cambiar su propio perfil, empleado vinculado ni estado. Otra persona administradora debe hacerlo.

## Requisitos para que el usuario pueda ingresar

Aunque la cuenta esté guardada, el ingreso se rechaza si:

- la cuenta, su perfil o el rol del perfil están **inactivos**;
- el empleado vinculado está inactivo;
- el rol exige un grupo ocupacional y el empleado no pertenece a él;
- el módulo requerido del rol no está activo en el hospital.

El usuario verá en el menú solo los módulos que el hospital tiene activos, que el rol permite **y** que el perfil concede.

## Validaciones y mensajes frecuentes

- "El usuario es requerido" / "El correo es requerido" / "El perfil es requerido" — complete el campo indicado.
- "La contraseña no cumple los requisitos mínimos" — revise la lista de verificación: todas las condiciones deben estar en verde.
- "La contraseña no puede ser igual al usuario ni al correo" — elija otra contraseña.
- "Ya existe un registro con ese username" / "Ya existe un registro con ese email" / "El identificador de acceso ya está ocupado" — otra cuenta de SIGARH ya usa ese login o correo (también se compara el login de una con el correo de la otra).
- "El usuario o correo ya existe en el panel hospitalario" — otra cuenta del Portal Hospital ya usa ese login o correo.
- "El perfil requiere un rol SIGARH activo" — el rol del perfil está inactivo.
- "Seleccione un perfil del panel hospitalario" — el perfil elegido no corresponde a una cuenta hospitalaria.
- "Seleccione un empleado del grupo ocupacional permitido por el rol" / "El empleado no pertenece a los grupos permitidos por el rol" — vincule un empleado de los grupos ocupacionales que admite el rol.
- "Vincule un empleado con profesión Médico Cirujano" — para cuentas de tipo Médico.
- "Vincule un empleado con profesión Enfermería" — para cuentas de tipo Enfermería.
- "No se pudieron cargar los empleados" — use **Reintentar** junto al campo **Empleado vinculado**.
- "Otra persona administradora debe modificar sus propias autorizaciones" — está intentando cambiar su propia cuenta.
