# Acceso al sistema

Esta página explica cómo llegar a la pantalla de ingreso de su portal, cómo iniciar y
cerrar sesión, y qué hacer si aparece un mensaje de error.

**Permiso necesario:** una cuenta de usuario activa, creada por el administrador de su
hospital (Portal Hospital y SIGARH) o por el administrador de la plataforma (Admin
Central).

## La página pública del hospital

Cada hospital tiene una página de presentación abierta al público. Allí los pacientes
encuentran los servicios del hospital y sus datos de contacto, y el personal encuentra
los botones para ingresar al sistema.

### Vista general de la página

- **Cabecera:** logo y nombre del hospital, el menú **Nuestro hospital**,
  **Servicios**, **Tu visita** y **Contacto**, y dos botones de acceso:
  **Portal SIGARH** y **Panel hospitalario**. En el celular, estos enlaces se abren
  con el botón de menú (tres rayas).
- **Inicio:** mensaje de bienvenida, botones **Ver servicios** y **Conocer el hospital**,
  y un acceso rápido a **Emergencias** si el hospital publica ese servicio.
- **¿Qué deseas realizar hoy?:** accesos a **Consultar nuestros servicios**,
  **Preparar mi visita**, **Ubicación y contacto** y **Accesos institucionales**.
- **Nuestra identidad institucional:** misión, visión y valores del hospital.
- **Nuestros servicios:** la cartera de servicios registrada por el hospital. Al hacer
  clic en un servicio se abre su detalle con el botón **Llamar al hospital** o
  **Consultar por correo**, según los datos de contacto disponibles. Si hay más de seis
  servicios, use **Ver todos los servicios**.
- **Conoce nuestros accesos institucionales:** tarjetas **App hospitalaria**
  (**Ingresar a App**) y **Portal SIGARH** (**Ingresar a SIGARH**).
- **Resolvemos tus primeras dudas:** preguntas frecuentes para pacientes.
- **Contacto y pie de página:** dirección, teléfono, correo y, de nuevo, los enlaces
  **App hospitalaria** y **Portal SIGARH**.

!!! note "Nota"
    Los botones **App hospitalaria**, **Panel hospitalario** e **Ingresar a App**
    llevan al mismo lugar: el inicio de sesión del **Portal Hospital**.

### Mensajes de la página pública

- "**Cargando información del hospital…**" — espere unos segundos.
- "**No pudimos cargar el hospital**" — hubo un problema al obtener los datos. Haga clic
  en **Volver a intentar**. Si persiste, comuníquelo a soporte.
- "**Este hospital no está activo actualmente.**" — el hospital fue desactivado en la
  plataforma; no se muestran los accesos. Consulte con la administración de su hospital.

## La dirección web de su hospital

Cada hospital puede tener su **propia dirección web (subdominio)**. Cuando usted entra
por esa dirección:

- Si abre la dirección principal, el sistema le muestra automáticamente la
  **página pública de su hospital**.
- Si abre la página de inicio de sesión general, el sistema lo lleva automáticamente
  al **inicio de sesión del Portal Hospital** de ese hospital.

Si entra por la dirección general de la plataforma (no la de su hospital), verá la
pantalla de acceso de **Admin Central**, que no es para el personal del hospital.

!!! tip "Consejo"
    Pida al área de informática de su hospital la dirección web correcta y guárdela en
    los favoritos de su navegador. Así siempre llegará a la página de su hospital.

## Ingresar al Portal Hospital o a SIGARH

Ambos portales usan una pantalla de ingreso muy parecida. A la izquierda se muestran el
logo y el nombre de su hospital; a la derecha, el formulario.

1. Desde la página pública del hospital, haga clic en **Panel hospitalario** (para el
   Portal Hospital) o en **Portal SIGARH**.
2. Verifique que arriba aparezca el nombre de **su** hospital.
3. En **Correo institucional**, escriba su correo. Cuando el formato es válido, aparece
   un check verde al final del campo.
4. En **Contraseña**, escriba su contraseña. Puede hacer clic en el icono del ojo
   (**Ver contraseña**) para comprobar lo que escribió.
5. Haga clic en **Ingresar al sistema** (Portal Hospital) o **Ingresar a SIGARH**.
   Mientras se valida, el botón muestra **Ingresando…**.
6. Si los datos son correctos, aparece el mensaje **Login exitoso** con su rol y su
   nombre, y se abre el [Escritorio](escritorio.md) del portal.

Otros enlaces de la pantalla de ingreso:

| Enlace | Qué hace |
|---|---|
| **Volver al hospital** | Regresa a la página pública del hospital. |
| **Ir a SIGARH** / **Ir a App hospitalaria** | Cambia a la pantalla de ingreso del otro portal del mismo hospital. |
| **¿Olvidaste tu contraseña? Contacta a soporte** | Abre la página de soporte. El sistema no tiene recuperación automática de contraseña. |
| **Contacta a soporte** / **Contactar a Mesa de Ayuda** | Abre la página de soporte. |

!!! warning "Importante"
    Su cuenta pertenece a un solo portal. Si su cuenta es del Portal Hospital, no podrá
    ingresar por SIGARH (y al revés). Si necesita trabajar en ambos portales, pida al
    administrador de su hospital una cuenta para cada uno.

## Ingresar a Admin Central

Este acceso es solo para los administradores de la plataforma. Requiere **verificación
en dos pasos** con una aplicación de autenticación en el celular (por ejemplo, Google
Authenticator o Authy).

1. En la pantalla **Inicia sesión**, escriba su **Correo electrónico** y su
   **Contraseña**.
2. Si desea que el sistema recuerde su correo en ese equipo, marque **Recordarme**.
   Solo se guarda el correo, nunca la contraseña ni la sesión.
3. Haga clic en **Iniciar sesión**.
4. Se abre la pantalla **Verificación en dos pasos**:
    - **La primera vez**, aparece un código QR. Escanéelo con su aplicación de
      autenticación. Si no puede escanearlo, ingrese en la aplicación el código que
      aparece debajo de "**¿No puedes escanear? Ingresa este código manualmente:**".
    - **Las siguientes veces**, solo se pide el código.
5. En **Código de verificación**, escriba los 6 dígitos que muestra su aplicación.
6. Haga clic en **Verificar y continuar**. Para regresar al paso anterior, haga clic en
   **Volver**.

!!! note "Nota"
    El código QR de la primera vez es válido por 15 minutos, y en los ingresos
    siguientes tiene 5 minutos para escribir el código. Si se vence, vuelva a iniciar
    sesión desde el principio.

## Cerrar sesión

En el **Portal Hospital** y en **SIGARH** puede cerrar sesión de dos formas:

- Al pie del menú lateral, haga clic en **Cerrar sesión**.
- En la cabecera, haga clic en su nombre (o sus iniciales) y elija **Cerrar Sesión**.

En **Admin Central**, haga clic en **Cerrar sesion** al pie del menú lateral, o en el
icono del engranaje (**Configuración**) de la cabecera y luego en **Cerrar Sesión**.

Al cerrar sesión, el sistema lo regresa a la pantalla de ingreso de su portal.

!!! warning "Importante"
    Cerrar sesión cierra **todas** las sesiones abiertas con su cuenta, también las de
    otros equipos o pestañas. Si tenía el sistema abierto en otra computadora, allí
    también tendrá que volver a ingresar.

En **SIGARH** y **Admin Central**, si al volver a la pantalla de ingreso aparece el
aviso "**Se cerró la sesión en este navegador, pero el servidor no pudo confirmar la
revocación. Si usaste un equipo compartido, cambia tu contraseña por seguridad.**", su
sesión se cerró en ese navegador, pero no se pudo confirmar el cierre en el servidor.
Si el equipo es compartido, vuelva a ingresar y cambie su contraseña desde
[Mi perfil](perfil-y-ajustes.md).

## Duración de la sesión

| Situación | Qué ocurre |
|---|---|
| Uso normal | Mientras trabaja, el sistema renueva su sesión automáticamente; no necesita hacer nada. |
| **30 minutos sin actividad** (sin hacer clic, escribir ni desplazarse) | La sesión se cierra sola y el sistema lo lleva a la pantalla de ingreso. |
| **24 horas** desde que inició sesión | La sesión se cierra aunque haya estado trabajando. Vuelva a ingresar. |
| Cambio de contraseña | La sesión se cierra y debe ingresar con la contraseña nueva. Vea [Mi perfil y ajustes](perfil-y-ajustes.md). |
| Intenta abrir un portal distinto al de su cuenta | El sistema cierra la sesión en ese navegador y le muestra la pantalla de ingreso del portal que intentó abrir. |

!!! tip "Consejo"
    Antes de alejarse de su puesto en un equipo compartido, cierre sesión. No confíe
    solo en el cierre automático por inactividad.

## Validaciones y mensajes frecuentes

### Al ingresar a cualquier portal

- "**Credenciales incorrectas**" — el correo o la contraseña no son correctos. Revise
  que no tenga activada la tecla de mayúsculas y vuelva a intentarlo.
- "**Credenciales incorrectas o identificador ambiguo**" (SIGARH) — el correo o la
  contraseña no son correctos. Si está seguro de sus datos, pida al administrador de
  SIGARH que revise su cuenta.
- "**Usuario inactivo**" — su cuenta fue desactivada. Pida al administrador de su
  hospital que la reactive.
- "**No tienes acceso al panel 'app'**" o "**No tienes acceso al panel 'sigarh'**" —
  su cuenta pertenece a otro portal. Ingrese por el portal correcto.
- "**Hospital no encontrado**" — no se pudo identificar su hospital. Ingrese desde la
  página pública o la dirección web de su hospital.
- "**El acceso a este hospital está desactivado.**" — el hospital está desactivado en
  la plataforma y el botón de ingreso queda bloqueado.
- "**No se pudo cargar el hospital.**" — haga clic en **Reintentar**. Mientras no
  cargue, el botón de ingreso queda bloqueado.

### Bloqueo por intentos fallidos

Para proteger las cuentas, el sistema bloquea temporalmente el ingreso después de
varios intentos fallidos en un lapso de 15 minutos:

- "**Demasiados intentos fallidos. Espera unos minutos antes de volver a intentar.**" —
  5 intentos fallidos con el mismo correo desde el mismo equipo o red.
- "**Demasiados intentos fallidos contra esta cuenta. Espera unos minutos.**" — 10
  intentos fallidos contra su cuenta, desde cualquier lugar.
- "**Demasiados intentos fallidos desde esta red. Espera unos minutos.**" — 20 intentos
  fallidos desde la misma red, con cualquier cuenta.

Espere unos minutos (como máximo 15) y vuelva a intentarlo. Si no recuerda su
contraseña, no siga probando: contacte a soporte o al administrador de su hospital.

### Al ingresar al Portal Hospital (configuración de la cuenta)

Estos mensajes indican que la cuenta existe y la contraseña es correcta, pero falta
completar su configuración. Debe resolverlos el administrador de SIGARH de su hospital
(vea [Permisos y módulos](permisos-y-modulos.md)):

- "**Asigne un perfil hospitalario a esta cuenta desde SIGARH > Mantenimiento >
  Usuarios**" — su cuenta no tiene un perfil asignado.
- "**El perfil y rol hospitalarios deben estar activos y corresponder a la cuenta**" —
  el perfil o el rol de su cuenta están inactivos, o no corresponden a su tipo de cuenta.
- "**El perfil hospitalario está inactivo o no corresponde al rol**" — igual que el
  caso anterior.
- "**El rol hospitalario está inactivo o no existe**" — el rol de su cuenta está
  desactivado.
- "**Vincule la cuenta médica a un empleado del hospital**" / "**Vincule la cuenta de
  enfermería a un empleado del hospital**" — las cuentas de médico y de enfermería
  deben estar vinculadas a su ficha de empleado en Recursos Humanos.
- "**El empleado vinculado está inactivo o pertenece a otro hospital**" — su ficha de
  empleado está inactiva.

### Al ingresar a SIGARH (configuración de la cuenta)

- "**El usuario requiere un perfil y rol activos**" — su cuenta no tiene perfil o rol,
  o están inactivos.
- "**El grupo ocupacional no está autorizado por el rol**" — su rol solo admite ciertos
  grupos ocupacionales y el suyo no está incluido.
- "**El módulo requerido por el rol no está habilitado**" — su rol depende de un módulo
  que el hospital no tiene activo.
- "**Usuario u hospital inactivo**" — su cuenta o el hospital están desactivados.

### Al ingresar a Admin Central

- "**Tu cuenta no tiene rol de administrador**" — la cuenta no tiene permisos para este
  portal.
- "**Código incorrecto**" — el código de 6 dígitos no es válido. Espere a que la
  aplicación muestre un código nuevo y escríbalo.
- "**Sesión de verificación expirada; vuelve a iniciar sesión**" — tardó demasiado en
  escribir el código. Haga clic en **Volver** e inicie sesión de nuevo.
