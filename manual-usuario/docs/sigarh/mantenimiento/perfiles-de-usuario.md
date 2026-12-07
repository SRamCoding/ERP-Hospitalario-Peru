# Perfiles de Usuario

Un Perfil de Usuario toma un [Rol del Sistema](roles-del-sistema.md) y decide qué parte de sus módulos recibirán realmente los usuarios. Es lo que se asigna a cada [usuario](usuarios.md). El perfil puede limitarse a **menos** de lo que el rol permite, **nunca a más**.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Perfiles de Usuario
**Permiso necesario:** submódulo *Perfiles de Usuario* del módulo *Mantenimiento* para ver la lista. Para crear, editar o eliminar, además, el permiso de acción **Administrar Seguridad** en su propio rol.

!!! info "Cadena de acceso"
    **Rol del Sistema → Perfil de Usuario → Usuario.** Vea [Cómo dar acceso a un usuario](index.md#como-dar-acceso-a-un-usuario).

## Vista general de la pantalla

La pantalla se titula **Perfiles de Usuario**. Arriba aparece el recuadro informativo **Roles → Perfiles → Usuarios**.

- **Botón de cabecera**: **Nuevo Perfil**. Aparece deshabilitado si usted no tiene el permiso **Administrar Seguridad** («Necesitas el permiso Administrar Seguridad para crear perfiles»).
- **Tarjetas de resumen**: **Total Perfiles**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar perfil por nombre...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Descripcion**, **Estado** (**Activo** / **Inactivo**) y **Acciones**: el icono del lápiz (**Editar**) y el de la papelera (**Eliminar**), deshabilitados sin el permiso **Administrar Seguridad**.

## Crear un perfil

1. Haga clic en **Nuevo Perfil**. Se abre la pantalla **Crear Perfil de Usuario** («Define un nuevo perfil con permisos especificos»).
2. Escriba el **Nombre** del perfil.
3. Elija el **Rol del Sistema**. Al elegirlo, el árbol **Modulos con acceso** se llena con los módulos y submódulos que ese rol permite.
4. Marque los **Modulos con acceso** que tendrá el perfil (vea [Seleccionar módulos](#seleccionar-modulos)).
5. Si desea, escriba una **Descripcion**.
6. Deje encendido **Perfil Activo** (o apáguelo si aún no debe usarse).
7. Haga clic en **Crear Perfil**, o en **Crear y otro** para seguir registrando. **Cancelar** vuelve a la lista.

En el panel lateral, el **Resumen** muestra el nombre, el rol elegido («Sin rol» si no eligió ninguno), cuántos módulos marcó y el estado.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Administrador», «Supervisor», «Consultor». No puede repetirse en el hospital. |
| **Rol del Sistema** | Sí | Rol base del perfil. La lista muestra cada rol con su panel entre paréntesis, por ejemplo «Médicos (Hospitalario)» o «RR. HH. (SIGARH)». Solo aparecen los roles **activos** cuyo módulo requerido esté habilitado en el hospital. |
| **Descripcion** | No | Descripción del perfil y sus responsabilidades. |
| **Modulos con acceso** | No | Módulos y submódulos que tendrán los usuarios con este perfil. Solo se muestran los que el rol permite. |
| **Perfil Activo** | — | Interruptor de estado. Los perfiles inactivos no estarán disponibles para asignarse a usuarios. |

!!! warning "Importante"
    El panel del perfil (SIGARH u Hospitalario) lo define el rol elegido. Un usuario con este perfil trabajará en ese portal.

## Seleccionar módulos

El árbol **Modulos con acceso** funciona igual que en [Roles del Sistema](roles-del-sistema.md#seleccionar-modulos-y-submodulos):

- La casilla de cada módulo marca o desmarca el módulo completo; la flecha despliega sus submódulos.
- El contador (por ejemplo **3/5**) indica cuántos submódulos están marcados.
- **Seleccionar todos** / **Quitar todos** marca o desmarca todo lo disponible.

Diferencias respecto del rol:

1. Solo aparecen los módulos que el rol permite. Si el rol concede un módulo completo, aparecen todos sus submódulos; si concede solo algunos submódulos, solo esos aparecen.
2. Si el rol concede solo algunos submódulos de un módulo, al marcar ese módulo en el perfil se marcan **esos submódulos uno por uno**, no el módulo completo.
3. Si cambia el **Rol del Sistema**, el sistema quita automáticamente los módulos marcados que el nuevo rol no permite.
4. Si el rol no tiene módulos permitidos, el árbol muestra «No hay modulos disponibles».

Debajo del árbol se lee: «Solo se muestran los modulos/submodulos que el rol seleccionado permite. Este perfil puede limitarse a menos de lo que el rol permite, nunca a más.»

!!! note "Submódulos con la etiqueta «Aún no restringe»"
    Son solo de referencia: hoy el acceso real sigue siendo al módulo completo en esos casos.

## Editar un perfil

1. En la lista, haga clic en el icono del lápiz (**Editar**).
2. Se abre la pantalla con el nombre del perfil como título («Actualiza los datos y permisos del perfil»).
3. Modifique lo necesario y haga clic en **Guardar Cambios**.

Al editar, la lista **Rol del Sistema** muestra todos los roles activos de ambos paneles.

!!! warning "Perfil en uso"
    Si el perfil ya está asignado a usuarios, puede cambiarle el rol solo por otro del **mismo panel y mismo tipo de cuenta hospitalaria**. Si necesita otro panel o tipo de cuenta, cree un perfil nuevo.

Los cambios de módulos se aplican a todos los usuarios que tienen el perfil.

## Activar o desactivar un perfil

1. Abra el perfil con el icono del lápiz (**Editar**).
2. Encienda o apague el interruptor **Perfil Activo**.
3. Haga clic en **Guardar Cambios**.

Un perfil inactivo no aparece al crear o editar usuarios, y los usuarios que ya lo tienen **no pueden ingresar** al sistema hasta que se reactive o se les asigne otro perfil.

!!! note "Eliminar"
    Los perfiles **no se eliminan**: al usar el icono de la papelera y confirmar, el sistema responde «Las cuentas y permisos se desactivan; no se eliminan para conservar auditoría». Para dejar de usarlo, desactívelo.

## Su propio perfil

No puede cambiar el rol, los módulos ni el estado del perfil que usted mismo tiene asignado. Otra persona administradora debe hacerlo.

## Validaciones y mensajes frecuentes

- "Seleccione un rol activo" — elija un **Rol del Sistema**.
- "El nombre del perfil es requerido" — complete el **Nombre**.
- "Los módulos deben estar permitidos por el rol y habilitados en el hospital" — algún módulo marcado ya no está permitido por el rol o el hospital lo desactivó. Revise el árbol.
- "El rol no es válido para SIGARH o su módulo requerido está deshabilitado" — el módulo requerido del rol no está activo en el hospital; elija otro rol o corrija el rol.
- "El nuevo rol debe conservar el panel y tipo de cuenta del perfil utilizado" — el perfil está en uso; elija un rol equivalente o cree un perfil nuevo.
- "Otra persona administradora debe modificar sus propias autorizaciones" — está intentando cambiar su propio perfil.
- "Ya existe un registro con ese nombre" — use otro nombre.

## Consejos

Asigne solo los módulos necesarios para cada perfil, siguiendo el principio de mínimo privilegio.
