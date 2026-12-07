# Permisos y módulos

Esta página explica, en lenguaje sencillo, por qué usted ve unos módulos del menú y
otros no, y qué hacer si necesita acceso a algo que no aparece.

## La idea en una frase

Usted ve un módulo solo si se cumplen **dos condiciones a la vez**:

1. **Su hospital tiene ese módulo activo** (contratado y habilitado en la plataforma).
2. **Su cuenta tiene permiso** para ese módulo, a través del **perfil** que le
   asignaron.

Si falta cualquiera de las dos, el módulo no aparece en su menú.

```mermaid
flowchart LR
    A["Módulos activos<br/>del hospital<br/>(Admin Central)"] --> C{"¿Cumple<br/>ambas?"}
    B["Permisos de su perfil<br/>(SIGARH › Mantenimiento)"] --> C
    C -- Sí --> D["El módulo aparece<br/>en su menú"]
    C -- No --> E["El módulo<br/>no aparece"]
```

## Nivel 1: los módulos activos del hospital

Cada hospital trabaja solo con los módulos que tiene habilitados. Los activa o
desactiva el administrador de la plataforma desde **Admin Central** (en la ficha de
cada hospital, por separado los **Módulos App** del Portal Hospital y los módulos de
SIGARH).

Si su hospital no tiene un módulo activo, **nadie** del hospital lo verá, sin importar
su perfil. Por ejemplo, si el hospital no tiene **Banco de Sangre**, ese grupo no
aparece para ningún usuario.

## Nivel 2: el rol y el perfil de su cuenta

Dentro del hospital, los permisos de cada persona se configuran en **SIGARH ›
Mantenimiento**, con tres piezas:

| Pieza | Dónde se configura | Para qué sirve |
|---|---|---|
| **Rol del Sistema** | SIGARH › Mantenimiento › **Roles del Sistema** | Define el **máximo** de módulos que pueden usar las personas con ese rol, en un portal (**Hospitalario** o **SIGARH**). Para el Portal Hospital también indica el **Tipo de cuenta hospitalaria** (Médico, Enfermería, Administrativo, Farmacéutico, Laboratorista, Cajero, Imagenólogo, Archivo clínico). Puede incluir además **Permisos de accion**, por ejemplo aprobar roles de turno o administrar la seguridad. |
| **Perfil de Usuario** | SIGARH › Mantenimiento › **Perfiles de Usuario** | Se basa en un rol y elige los **Modulos con acceso**. Un perfil puede tener menos módulos que su rol, **nunca más**. |
| **Usuario** | SIGARH › Mantenimiento › **Usuarios** | Su cuenta. Tiene asignado un **Perfil**; "**El rol y los módulos se toman del perfil seleccionado**". |

En resumen: **Hospital › Rol › Perfil › Usuario**. Cada nivel solo puede recortar lo
que permite el nivel anterior, nunca ampliarlo.

!!! note "Nota"
    Los permisos pueden ser tan detallados como una **pantalla** dentro de un módulo.
    Por ejemplo, una enfermera puede tener acceso a **Registro de Triaje** y **Citas por
    Confirmar** de Consulta Externa, pero no a **Registro de atenciones**. Por eso es
    posible ver un grupo del menú con solo algunas de sus opciones.

## Qué determina su perfil

- **Lo que aparece en el menú lateral**: solo grupos y opciones permitidos.
- **El escritorio**: los indicadores, gráficos y accesos rápidos de los módulos
  permitidos. En el Portal Hospital, el tipo de cuenta (Médico, Enfermera, Cajero,
  etc.) define además qué escritorio ve. Vea [El escritorio](escritorio.md).
- **Los avisos** de la campana de pendientes.
- **Las acciones disponibles**: en algunas pantallas, como las de seguridad de SIGARH,
  los botones de crear, editar o eliminar quedan deshabilitados si su rol no tiene el
  permiso de acción correspondiente (por ejemplo, "**Necesitas el permiso Administrar
  Seguridad**").

Si usted escribe directamente en el navegador la dirección de una pantalla del Portal
Hospital a la que no tiene acceso, el sistema lo devuelve al **Escritorio**.

!!! info "Pantallas que todos pueden usar"
    **Escritorio**, **Mi Perfil** y, en el Portal Hospital, **Ajustes**, están
    disponibles para todos los usuarios, sin importar su perfil.

## Requisitos adicionales de algunas cuentas

Para poder ingresar, algunas cuentas necesitan configuración extra:

- Las cuentas de **Médico** y **Enfermería** del Portal Hospital deben estar
  **vinculadas a una ficha de empleado** activa del hospital.
- Si el rol limita los **Grupos ocupacionales permitidos**, solo pueden ingresar
  empleados de esos grupos.
- Si el rol tiene un **Modulo requerido**, ese módulo debe estar activo en el hospital.
- Las cuentas del Portal Hospital (salvo las de tipo administrador) deben tener un
  perfil asignado.

Si falta algo, verá un mensaje al iniciar sesión. Los mensajes y su significado están
en [Acceso al sistema](acceso-al-sistema.md#al-ingresar-al-portal-hospital-configuracion-de-la-cuenta).

## No veo un módulo que necesito: ¿qué hago?

1. **Confirme que ingresó al portal correcto.** Los módulos clínicos están en el
   **Portal Hospital**; Recursos Humanos, roles de turno, infraestructura y
   mantenimiento están en **SIGARH**.
2. **Recargue la página** (tecla **F5**) o cierre sesión y vuelva a ingresar. Si le
   acaban de dar un permiso, así se actualiza su menú.
3. Si sigue sin aparecer, **solicite el acceso**:

| Situación | A quién pedirlo |
|---|---|
| Un compañero de su hospital con funciones similares **sí** ve el módulo. | Al **administrador de SIGARH** de su hospital (normalmente el área de informática o de Recursos Humanos), para que revise su **Perfil de Usuario** o le asigne otro. |
| **Nadie** en su hospital ve el módulo. | Probablemente el hospital no lo tiene activo. La **dirección o administración del hospital** debe solicitarlo al administrador de la plataforma (**Admin Central**). |
| Ve el módulo pero un botón aparece deshabilitado. | Al **administrador de SIGARH**, para que revise los **Permisos de accion** de su rol. |
| No puede ingresar y aparece un mensaje sobre perfil, rol o empleado. | Al **administrador de SIGARH** de su hospital. |

!!! tip "Consejo"
    Al pedir un acceso, indique: su nombre y correo de ingreso, el portal (Portal
    Hospital o SIGARH), el nombre exacto del módulo u opción del menú que necesita y,
    si lo hubo, el texto del mensaje que vio. Así el administrador podrá resolverlo más
    rápido.

## Para administradores de SIGARH

Si usted administra los usuarios de su hospital, la configuración de roles, perfiles y
usuarios se explica en la guía de [SIGARH](../sigarh/index.md), sección
**Mantenimiento**.
