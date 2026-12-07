# Mantenimiento

El módulo **Mantenimiento** de SIGARH reúne los catálogos básicos del hospital (departamentos, servicios, profesiones, guardias, actividades, etc.) y la **seguridad**: los usuarios que ingresan al sistema y los permisos que tiene cada uno. Lo que se configura aquí lo usan después Recursos Humanos, la Creación de Roles de turno y el Portal Hospital.

**Ruta de menú:** Portal SIGARH › Mantenimiento
**Permiso necesario:** módulo *Mantenimiento* habilitado en su perfil. Si su perfil solo tiene algunos submódulos, el menú muestra únicamente esos.

## ¿Quién lo usa?

- **Administradores del hospital** y **personal de Tecnologías de la Información**: crean los usuarios y definen qué puede hacer cada uno.
- **Personal de Recursos Humanos**: mantiene los catálogos de personal (grupos ocupacionales, profesiones, tipos de trabajador, niveles remunerativos).
- **Responsables de programación de turnos**: mantienen los tipos y horarios de guardia, las tarifas de guardia y las actividades.

## Permisos dentro del módulo

Tener el submódulo en su perfil le permite **ver** la lista. Para **crear, editar o eliminar** se necesita además un *permiso de acción* de su Rol del Sistema:

| Pantallas | Permiso de acción necesario para modificar |
|---|---|
| **Usuarios**, **Perfiles de Usuario**, **Roles del Sistema** | **Administrar Seguridad** |
| Todos los demás catálogos | **Administrar Mantenimiento** |

En las pantallas de seguridad, si no tiene **Administrar Seguridad**, los botones **Nuevo...**, editar y eliminar aparecen deshabilitados y al pasar el mouse se lee «Necesitas el permiso Administrar Seguridad». En los demás catálogos, si intenta guardar sin **Administrar Mantenimiento**, el sistema muestra un mensaje que indica el permiso requerido.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Usuarios](usuarios.md) | Cuentas de acceso a SIGARH y al Portal Hospital. |
| [Departamentos](departamentos.md) | Áreas grandes del hospital que agrupan servicios. |
| [Servicios](servicios.md) | UPSS del hospital y sus servicios asistenciales. |
| [Dependencias](dependencias.md) | Unidades organizativas administrativas o asistenciales. |
| [Tipos de Trabajador](tipos-de-trabajador.md) | Modalidad de contratación (Nombrado, CAS, etc.). |
| [Tipos de Guardia](tipos-de-guardia.md) | Clases de guardia y su duración. |
| [Niveles Remunerativos](niveles-remunerativos.md) | Niveles de remuneración del personal. |
| [Horarios de Guardia](horarios-de-guardia.md) | Franjas horarias de inicio y fin de cada guardia. |
| [Tipos de Actividad](tipos-de-actividad.md) | Agrupación de las actividades complementarias. |
| [Actividades](actividades.md) | Lo que hace el personal en su rol de turno. |
| [Guardias Valorizadas](guardias-valorizadas.md) | Tarifas (importe en soles) de cada tipo de guardia. |
| [Roles del Sistema](roles-del-sistema.md) | Conjunto máximo de módulos y permisos de un tipo de usuario. |
| [Perfiles de Usuario](perfiles-de-usuario.md) | Recorte del rol que se asigna a los usuarios. |
| [Profesiones](profesiones.md) | Profesiones del personal y su grupo ocupacional. |
| [Grupos Ocupacionales](grupos-ocupacionales.md) | Agrupación del personal según su naturaleza ocupacional. |

## Orden recomendado de configuración inicial

Varios catálogos dependen de otros: una lista desplegable solo muestra registros que ya existen y están activos. Para evitar volver atrás, configure en este orden:

1. **[Grupos Ocupacionales](grupos-ocupacionales.md)**: son la base de profesiones, tarifas y restricciones de los roles.
2. **[Profesiones](profesiones.md)**: cada profesión pertenece a un grupo ocupacional.
3. **[Tipos de Trabajador](tipos-de-trabajador.md)** y **[Niveles Remunerativos](niveles-remunerativos.md)**: se usan en la ficha del empleado.
4. **[Departamentos](departamentos.md)** → **[Servicios](servicios.md)** → **[Dependencias](dependencias.md)**: una dependencia se vincula a un departamento y a un servicio de ese departamento.
5. **[Tipos de Guardia](tipos-de-guardia.md)** → **[Horarios de Guardia](horarios-de-guardia.md)** → **[Guardias Valorizadas](guardias-valorizadas.md)**: el horario y la tarifa se calculan a partir del tipo de guardia.
6. **[Tipos de Actividad](tipos-de-actividad.md)** → **[Actividades](actividades.md)**.
7. Registre a los empleados en [Recursos Humanos › Empleados](../recursos-humanos/empleados.md) (necesario para las cuentas de médicos y enfermeras).
8. **Seguridad**: **[Roles del Sistema](roles-del-sistema.md)** → **[Perfiles de Usuario](perfiles-de-usuario.md)** → **[Usuarios](usuarios.md)** (vea la sección siguiente).

## Cómo dar acceso a un usuario

!!! warning "Importante"
    Un usuario nunca recibe módulos directamente. Sus permisos vienen siempre de la cadena **Rol del Sistema → Perfil de Usuario → Usuario**. Este mismo orden se indica en el recuadro **Roles → Perfiles → Usuarios** que aparece en las tres pantallas de seguridad.

```mermaid
flowchart LR
    H["Módulos contratados<br/>por el hospital"] --> R["1. Rol del Sistema<br/>panel + módulos permitidos<br/>+ permisos de acción"]
    R --> P["2. Perfil de Usuario<br/>elige el rol y recorta<br/>sus módulos"]
    P --> U["3. Usuario<br/>login, correo, contraseña,<br/>empleado y perfil"]
    U --> A["Acceso efectivo:<br/>lo que el hospital tiene,<br/>el rol permite y el perfil concede"]
```

1. **Cree el Rol del Sistema** en [Roles del Sistema](roles-del-sistema.md):
    - Elija el **Panel**: **SIGARH** (para personal que usará este portal) u **Hospitalario** (para personal del Portal Hospital; en este caso elija también el **Tipo de cuenta hospitalaria**, por ejemplo **Médico**).
    - Marque los **Modulos permitidos** (puede bajar a nivel de submódulo).
    - Si es un rol de SIGARH, marque los **Permisos de accion** que correspondan.
2. **Cree el Perfil de Usuario** en [Perfiles de Usuario](perfiles-de-usuario.md):
    - Elija el **Rol del Sistema** creado en el paso anterior.
    - Marque los **Modulos con acceso**. Solo aparecen los que el rol permite: el perfil puede tener menos que el rol, nunca más.
3. **Cree el Usuario** en [Usuarios](usuarios.md):
    - Ingrese **Usuario (login)**, **Correo electrónico** y **Contraseña**.
    - Elija el **Perfil**. El panel de la cuenta (SIGARH u Hospitalario) se toma del perfil.
    - Si corresponde, elija el **Empleado vinculado** (obligatorio en la práctica para médicos y enfermeras).
4. Entregue al usuario su login y contraseña por un canal seguro. La contraseña no vuelve a mostrarse.

**¿Qué módulos verá finalmente el usuario?** Solo los que cumplen las tres condiciones a la vez:

- el hospital tiene el módulo contratado y activo;
- el **Rol del Sistema** lo permite; y
- el **Perfil de Usuario** lo concede.

Además, el menú solo muestra los submódulos concedidos. Si un rol permite un módulo completo, el usuario ve todos sus submódulos.

!!! tip "Consejo"
    Cree pocos roles amplios (por ejemplo, uno por tipo de cuenta) y varios perfiles más específicos a partir de ellos. Así, para cambiar el alcance de un grupo de usuarios basta con editar su perfil.

## Reglas comunes a todos los catálogos

- **Activo / Inactivo**: cada registro tiene un interruptor de estado. Los registros inactivos no aparecen para ser asignados en otras pantallas, pero se conservan.
- **Nombre y código únicos**: dentro del hospital no puede repetir el **Nombre** ni el **Codigo** de otro registro del mismo catálogo. El código se guarda en mayúsculas.
- **Registros en uso**: si un registro ya está siendo usado por otros (por ejemplo, un tipo de guardia que ya tiene horarios), el sistema no permite cambiar sus datos, incluido el estado (solo la **Descripcion**), ni eliminarlo. Cree un registro nuevo en su lugar. Esta regla no aplica a Usuarios, Perfiles de Usuario ni Roles del Sistema.
- **Eliminar**: se hace con el icono de la papelera (**Eliminar**). El sistema pide confirmación en una ventana **Confirmar eliminación** con los botones **Sí, continuar** y **Cancelar**.
- **Crear y otro**: en los formularios de creación, este botón guarda el registro y deja el formulario vacío para registrar el siguiente.
- **Listas**: muestran 50 registros a la vez; use **Cargar más** al pie de la tabla para ver los siguientes. Los filtros **Todos / Activos / Inactivos** muestran el total de cada grupo, y **Limpiar** quita la búsqueda y el filtro.

## Mensajes frecuentes

- "Ya existe un registro con ese nombre" / "Ya existe un registro con ese codigo" — otro registro del mismo catálogo ya usa ese dato. Cambie el nombre o el código.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el registro está en uso; no se pueden cambiar sus datos.
- "No puede eliminar un catálogo utilizado por otros registros" — el registro está en uso y debe conservarse.
- "Hospital o módulo Mantenimiento inactivo" — el hospital no tiene el módulo Mantenimiento activo; comuníquese con el administrador de la plataforma.
- "Su perfil no permite este catalogo" — su perfil no incluye ese submódulo de Mantenimiento.
