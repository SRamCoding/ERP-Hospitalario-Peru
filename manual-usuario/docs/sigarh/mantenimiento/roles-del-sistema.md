# Roles del Sistema

Un Rol del Sistema define el **máximo** que puede hacer un tipo de usuario: a qué portal (panel) pertenece, qué módulos y submódulos puede llegar a usar, qué acciones especiales puede realizar y, opcionalmente, qué grupos ocupacionales pueden recibirlo. Los roles no se asignan directamente a las personas: se usan para crear [Perfiles de Usuario](perfiles-de-usuario.md), y estos se asignan a los [Usuarios](usuarios.md).

**Ruta de menú:** Portal SIGARH › Mantenimiento › Roles del Sistema
**Permiso necesario:** submódulo *Roles del Sistema* del módulo *Mantenimiento* para ver la lista. Para crear, editar o eliminar, además, el permiso de acción **Administrar Seguridad** en su propio rol.

!!! info "Cadena de acceso"
    **Rol del Sistema → Perfil de Usuario → Usuario.** Vea [Cómo dar acceso a un usuario](index.md#como-dar-acceso-a-un-usuario).

## Vista general de la pantalla

La pantalla se titula **Roles del Sistema** («Roles y permisos por panel»). Arriba aparece el recuadro informativo **Roles → Perfiles → Usuarios**, que recuerda el orden de configuración.

- **Botón de cabecera**: **Nuevo Rol**. Aparece deshabilitado si usted no tiene el permiso **Administrar Seguridad** («Necesitas el permiso Administrar Seguridad para crear roles»).
- **Tarjetas de resumen**: **Total Roles**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar rol por nombre o codigo...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** (cada uno con su cantidad) y **Limpiar**.
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Codigo** | Código interno del rol. |
| **Nombre** | Nombre visible. |
| **Panel** | **SIGARH** u **Hospitalario**. |
| **Descripcion** | Texto descriptivo, o «-». |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | El icono del lápiz (**Editar**) y el de la papelera (**Eliminar**). Ambos se deshabilitan sin el permiso **Administrar Seguridad**. |

Al pie se indica cuántos roles se muestran y, si hay más, el botón **Cargar más**.

## Crear un rol del sistema

1. Haga clic en **Nuevo Rol**. Se abre la pantalla **Crear Rol del Sistema** («Define permisos por panel y módulo»).
2. Complete la tarjeta **Configuracion del Rol** (vea la tabla de campos).
3. Elija primero el **Panel**: al cambiarlo, el sistema recarga la lista de módulos de ese panel y **borra** los módulos marcados, el **Modulo requerido**, los **Permisos de accion** y el **Alcance global**.
4. Marque los **Modulos permitidos** (vea [Seleccionar módulos y submódulos](#seleccionar-modulos-y-submodulos)).
5. Si corresponde, marque los **Grupos ocupacionales permitidos** y los **Permisos de accion**.
6. Haga clic en **Crear Rol**, o en **Crear y otro** para guardar y registrar otro rol. **Cancelar** vuelve a la lista sin guardar.

En el panel lateral, el **Resumen** muestra en tiempo real el código, el nombre, el panel, cuántos módulos y grupos ha marcado y el estado.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Codigo interno** | Sí | Identificador del rol, por ejemplo `ADMIN_SIGARH`. Se guarda en mayúsculas. Hasta 100 caracteres. Se recomienda usar MAYÚSCULAS con guion bajo (ej. `SUPERVISOR_RRHH`). |
| **Nombre visible** | Sí | Nombre que se muestra al elegir el rol, por ejemplo «Administrador SIGARH». |
| **Panel** | Sí (por defecto **SIGARH**) | **SIGARH**: el rol es para personal que trabajará en el portal SIGARH. **Hospitalario**: el rol es para personal que trabajará en el Portal Hospital. |
| **Tipo de cuenta hospitalaria** | Sí, solo si el panel es **Hospitalario** | **Médico**, **Enfermería**, **Administrativo**, **Farmacéutico**, **Laboratorista**, **Cajero**, **Imagenólogo** o **Archivo clínico**. Define el tipo de cuenta que tendrán los usuarios en el Portal Hospital. Al cambiarlo se borran los módulos, los grupos ocupacionales y el módulo requerido marcados. |
| **Modulo requerido** | No | Un módulo que el hospital debe tener activo para que el rol funcione. Por defecto **Ninguno**. Si lo elige, ese módulo también debe estar entre los **Modulos permitidos**. |
| **Descripcion** | No | Descripción del rol y su alcance. |
| **Modulos permitidos** | No | Árbol de módulos y submódulos a los que podrán acceder los usuarios con este rol. Solo aparecen los módulos que el hospital tiene contratados para el panel elegido. |
| **Grupos ocupacionales permitidos** | No | Si marca uno o más grupos, solo los usuarios vinculados a un empleado de esos grupos podrán usar el rol. Vacío = sin restricción por grupo ocupacional. |
| **Permisos de accion** | No (solo panel **SIGARH**) | Acciones especiales. Vea la tabla siguiente. |
| **Alcance global** | No (apagado por defecto) | Si está apagado, un permiso como **Aprobar roles de turno** solo aplica al empleado marcado como jefe del servicio del rol de turno. Si está encendido, aplica a todos los servicios. |
| **Rol Activo** | — | Interruptor de estado. Encendido por defecto. |

### Permisos de acción

Ver un módulo no implica poder modificar o aprobar en él. Estas acciones se otorgan aparte (solo existen para roles del panel **SIGARH**):

| Permiso | Qué habilita | Requisito |
|---|---|---|
| **Aprobar roles de turno** | Aprobar los roles de turno en Roles Pendientes. | El rol debe incluir el módulo **Roles Pendientes**. |
| **Administrar Mantenimiento (crear/editar catalogos)** | Crear, editar y eliminar en los catálogos de Mantenimiento (departamentos, servicios, guardias, etc.). | El rol debe incluir el módulo **Mantenimiento**. |
| **Administrar Seguridad (crear/editar/eliminar Usuarios, Perfiles y Roles del Sistema; sin esto solo puede verlos)** | Gestionar Usuarios, Perfiles de Usuario y Roles del Sistema. | El rol debe incluir el módulo **Mantenimiento**. |

!!! warning "Importante"
    Usted solo puede otorgar permisos de acción que **usted mismo tiene**, y solo puede activar **Alcance global** si su propio rol lo tiene activado. Así se evita que alguien cree un rol con más poder que el suyo.

## Seleccionar módulos y submódulos

La lista **Modulos permitidos** es un árbol:

- Cada **módulo** tiene una casilla. A su derecha, un contador como **2/7** indica cuántos de sus submódulos están marcados.
- La flecha a la izquierda de un módulo despliega sus **submódulos**, cada uno con su propia casilla.
- La casilla del módulo tiene tres estados: marcada (todos los submódulos), parcialmente marcada (solo algunos) o vacía (ninguno).

Cómo se comporta:

1. **Marcar la casilla de un módulo** concede el módulo completo, incluidos los submódulos que se agreguen en el futuro.
2. **Hacer clic en un módulo parcialmente marcado** lo marca por completo; hacer clic en un módulo totalmente marcado lo desmarca por completo.
3. **Desmarcar un submódulo** de un módulo completo deja marcados solo los demás submódulos.
4. **Marcar uno a uno todos los submódulos** equivale a marcar el módulo completo.
5. El enlace **Seleccionar todos** / **Quitar todos**, a la derecha del título, marca o desmarca todos los módulos de una vez.

Debajo del árbol se lee: «Modulos a los que los usuarios con este rol podran acceder. Puedes limitar el acceso a submodulos especificos dentro de cada modulo.»

!!! note "Submódulos con la etiqueta «Aún no restringe»"
    En los roles del panel **Hospitalario**, algunos submódulos llevan la etiqueta **Aún no restringe**. Son solo de referencia: el usuario seguirá viendo **todo el módulo** aunque usted marque solo ese submódulo. Los que no tienen la etiqueta (los de **Consulta Externa** y **Seguimiento de pacientes hospitalizados**) sí limitan el acceso de verdad.

### Submódulos del panel SIGARH

En el panel **SIGARH**, cada submódulo corresponde a una opción del menú lateral. Por ejemplo, el módulo **Mantenimiento** tiene los submódulos **Usuarios**, **Departamentos**, **Servicios**, **Dependencias**, **Tipos de Trabajador**, **Tipos de Guardia**, **Niveles Remunerativos**, **Horarios de Guardia**, **Tipos de Actividad**, **Actividades**, **Guardias Valorizadas**, **Roles del Sistema**, **Perfiles de Usuario**, **Profesiones** y **Grupos Ocupacionales**. Un usuario solo verá en el menú las opciones cuyo submódulo tenga concedido.

## Editar un rol

1. En la lista, haga clic en el icono del lápiz (**Editar**) del rol.
2. Se abre la pantalla con el nombre del rol como título («Actualiza los datos y permisos del rol»), con los mismos campos que al crear.
3. Modifique lo necesario y haga clic en **Guardar Cambios**.

Al editar, el **Codigo interno** deja de ser obligatorio en pantalla; el **Nombre visible** sigue siéndolo.

!!! warning "Rol en uso"
    Si el rol ya está asignado a algún perfil, **no se puede cambiar su Panel ni su Tipo de cuenta hospitalaria**. Cree un rol nuevo en su lugar.

Los cambios en los módulos permitidos se aplican a todos los perfiles y usuarios que usan el rol: si quita un módulo al rol, los usuarios dejan de verlo aunque su perfil lo tenga marcado.

## Activar o desactivar un rol

1. Abra el rol con el icono del lápiz (**Editar**).
2. Encienda o apague el interruptor **Rol Activo**.
3. Haga clic en **Guardar Cambios**.

Un rol inactivo no se ofrece al crear perfiles, y los usuarios cuyos perfiles dependen de él **no pueden ingresar** al sistema hasta que se reactive o se les asigne otro perfil.

!!! note "Eliminar"
    Los roles del sistema **no se eliminan**: al usar el icono de la papelera y confirmar, el sistema responde «Las cuentas y permisos se desactivan; no se eliminan para conservar auditoría». Para dejar de usar un rol, desactívelo.

## Su propio rol

No puede modificar los módulos, permisos de acción, alcance global ni el estado del rol que usted mismo tiene asignado. Otra persona administradora debe hacerlo.

## Validaciones y mensajes frecuentes

- "El codigo interno es requerido" / "El nombre visible es requerido" — complete el campo indicado.
- "El nombre del rol es requerido" — al editar, el **Nombre visible** no puede quedar vacío.
- "Seleccione el tipo de cuenta hospitalaria" — en un rol del panel **Hospitalario**, elija el **Tipo de cuenta hospitalaria**.
- "Las acciones SIGARH no se asignan al panel hospitalario" — los permisos de acción solo existen para roles del panel SIGARH.
- "Los módulos deben existir y estar habilitados para SIGARH en este hospital" — algún módulo marcado (o el módulo requerido) no está contratado o activo para el hospital.
- "El módulo requerido debe estar incluido entre los permitidos" — marque en el árbol el mismo módulo que eligió como **Modulo requerido**.
- "Administrar requiere el módulo Mantenimiento" — para otorgar **Administrar Mantenimiento** o **Administrar Seguridad**, incluya el módulo **Mantenimiento**.
- "Aprobar turnos requiere el módulo Roles Pendientes" — incluya el módulo **Roles Pendientes**.
- "No puede otorgar permisos que usted mismo no tiene" — quite el permiso de acción que usted no tiene.
- "No puede otorgar alcance global sin tenerlo usted mismo" — apague **Alcance global**.
- "No cambie el panel o tipo de cuenta de un rol utilizado; cree otro rol" — el rol está en uso; cree uno nuevo.
- "Otra persona administradora debe modificar sus propias autorizaciones" — está intentando cambiar su propio rol.
- "Ya existe un registro con ese nombre" / "Ya existe un registro con ese codigo" — use otro nombre o código.

## Consejos

- Use códigos en MAYÚSCULAS con guion bajo para mantener la consistencia.
- Conceda solo los módulos necesarios (principio de mínimo privilegio) y afine el detalle en el perfil.
- Para personal médico: elija **Panel** **Hospitalario** y **Tipo de cuenta hospitalaria** **Médico**; luego cree su perfil y, al crear el usuario, vincule al empleado. Toda esta gestión se hace en SIGARH.
