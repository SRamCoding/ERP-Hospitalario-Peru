# Hospitales

En esta pantalla se registran y administran los hospitales (establecimientos) de la plataforma: su identidad, su nivel, sus módulos activos y su estado. Al crear un hospital, el sistema prepara automáticamente su espacio de trabajo y sus dos cuentas iniciales (proceso llamado **aprovisionamiento**).

**Ruta de menú:** Admin Central › Administración global › Hospitales
**Permiso necesario:** cuenta del panel Admin Central. Para crear, editar, activar/desactivar o reintentar se necesita una cuenta **sin** acceso de solo lectura.

## Vista general de la pantalla

La cabecera muestra el título **Hospitales** ("Establecimientos registrados en la plataforma") y el botón **Nuevo Hospital**.

Debajo hay cuatro indicadores: **Total Hospitales**, **Activos**, **Inactivos** y **Modulos / Hospital** (promedio de módulos activos por hospital).

### Filtros

- Cuadro **Buscar hospital por nombre...**: filtra por nombre o por dominio.
- Botones **Todos**, **Activos** e **Inactivos**, cada uno con su cantidad.
- A la derecha se ve el número de resultados y, si hay algún filtro aplicado, el botón **Limpiar**.

### Tabla de hospitales

| Columna | Contenido |
|---|---|
| **Hospital** | Nombre del hospital. |
| **Dominio** | Dirección web de acceso del hospital. |
| **Nivel** | Código del nivel hospitalario (por ejemplo, II-1), con su color. Un guion si no tiene nivel. |
| **Modulos** | Cantidad de módulos activos y una barra que indica qué parte del catálogo tiene activada. |
| **Estado** | **Activo**, **Inactivo**, **Aprovisionando...** o **Error al aprovisionar** (vea [Estados](#estados)). |
| **Acciones** | Botones descritos abajo. |

Botones de la columna **Acciones** (pase el puntero sobre cada icono para ver su nombre):

| Icono | Nombre | Qué hace |
|---|---|---|
| Flechas circulares | **Reintentar aprovisionamiento** | Solo aparece si el hospital está en **Error al aprovisionar**. Abre la pantalla de reintento. |
| Globo terráqueo | **Ver landing** | Abre en otra pestaña la página pública del hospital. |
| Cuadrícula | **Panel Hospitalario** | Abre en otra pestaña el inicio de sesión del Portal Hospital de ese hospital. |
| Carpeta | **Panel SIGARH** | Abre en otra pestaña el inicio de sesión de SIGARH de ese hospital. |
| Lápiz | **Editar hospital** | Abre la pantalla de edición. |
| Ojo / ojo tachado | **Activar** / **Desactivar** | Cambia el estado del hospital al instante. |

!!! note "Nota"
    Mientras un hospital está **Aprovisionando...** o en **Error al aprovisionar**, los botones **Ver landing**, **Panel Hospitalario**, **Panel SIGARH** y **Activar**/**Desactivar** quedan deshabilitados, porque el hospital todavía no tiene su espacio de trabajo listo.

Si hay hospitales en **Aprovisionando...**, la lista se actualiza sola cada pocos segundos hasta que terminen; no necesita recargar la página.

## Registrar un hospital nuevo

El registro se hace con un asistente de 4 pasos: **Nivel**, **Identidad**, **Usuarios** y **Módulos**. En la parte superior se ve el avance; a la derecha, los paneles **Resumen** (con barra de **Progreso**), **Checklist**, **Tip** y **Estadísticas**.

1. En **Hospitales**, haga clic en **Nuevo Hospital**. Se abre la pantalla **Configurar Hospital**.
2. Complete cada paso y pulse **Siguiente**. Puede volver al paso anterior con **Atrás**.
3. En el último paso, pulse **Crear Hospital**. Para salir sin guardar, pulse **Cancelar**.

### Paso 1: Nivel

En la tarjeta **Nivel de Complejidad** ("MINSA Perú — Determina los módulos disponibles") aparecen los niveles hospitalarios registrados.

1. Haga clic en la tarjeta del nivel que corresponde al hospital.
2. Al seleccionarlo, la tarjeta muestra los módulos que trae por defecto, agrupados en **App** y **SIGARH**.

Mientras no elija un nivel verá el aviso "Selecciona un nivel para continuar" y el botón **Siguiente** estará deshabilitado.

!!! tip "Consejo"
    Los niveles y sus módulos por defecto se configuran en [Niveles hospitalarios](niveles-hospitalarios.md). Si el nivel que necesita no aparece, créelo primero allí.

### Paso 2: Identidad

Tarjeta **Identidad del Hospital** ("Datos principales del establecimiento").

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Logo del hospital** | No | Imagen PNG, JPG o WebP de hasta 2 MB. Se muestra en los accesos de App y SIGARH y en la historia clínica en PDF. Use **Subir logo**, **Cambiar logo** o **Quitar**. |
| **Nombre del Hospital** | Sí | Nombre del establecimiento. Mínimo 3 caracteres. |
| **Subdominio** | Sí | Primera parte de la dirección web del hospital. A la derecha se ve el dominio base fijo. Se completa solo a partir del nombre (vea el consejo de abajo), pero puede escribirlo a mano. Solo letras minúsculas, números y guiones. **No podrá modificarse después.** |
| **RUC** | No | Si se ingresa, debe tener exactamente 11 dígitos. |
| **Nivel Seleccionado** | — | Solo lectura: muestra el nivel elegido en el paso 1. |
| **Teléfono** | No | Teléfono de contacto. |
| **Email de contacto** | No | Correo de contacto del hospital. |
| **Dirección** | No | Dirección del establecimiento. |
| **Misión** | No | Texto que se muestra en la página pública del hospital. |
| **Visión** | No | Texto que se muestra en la página pública del hospital. |
| **Valores** | No | Texto que se muestra en la página pública del hospital. |

!!! tip "Consejo"
    El subdominio se genera a partir del nombre: se quitan tildes y signos y los espacios se cambian por guiones. Si el resultado tiene más de 20 caracteres, se usan las iniciales de las palabras (sin contar "de", "del", "la", "el", "los", "las", "y", "san", "santa"). En cuanto usted edite el subdominio a mano, deja de cambiar al modificar el nombre.

### Paso 3: Usuarios

Tarjeta **Usuarios de Acceso** ("Crea las cuentas para administrar el hospital"). Se crean dos cuentas, cada una con sus propios campos:

- **Administrador del Hospital**: acceso al panel de admisiones, caja y operaciones clínicas (Portal Hospital).
- **Usuario SIGARH**: acceso a configuración: médicos, turnos, recursos humanos (SIGARH).

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre Completo** | Sí | Nombre de la persona responsable de la cuenta. |
| **Correo Electrónico** | Sí | Correo con el que iniciará sesión. Debe tener formato válido y ser **distinto** en las dos cuentas. |
| **Contraseña** | Sí | Debe cumplir la lista que aparece debajo: **8+ caracteres**, **Minúscula**, **Mayúscula**, **Número** y **Carácter especial**. Cada requisito se marca en verde al cumplirse. |
| **Confirmar Contraseña** | Sí | Repita la contraseña. Si no coincide, verá "Las contraseñas no coinciden" mientras escribe. |

El botón **Siguiente** permanece deshabilitado hasta que ambas cuentas tengan correo, contraseña y confirmación coincidente.

### Paso 4: Módulos

Tarjeta **Módulos Activos** ("Basado en el nivel ..."). Muestra los módulos que se activarán, tomados del nivel elegido:

- **Panel Administrativo**: módulos del Portal Hospital.
- **Panel SIGARH**: módulos de SIGARH.
- Al pie, el **Total** de módulos y el desglose App / SIGARH.

En este paso los módulos solo se revisan; no se pueden cambiar aquí. Una vez creado el hospital, puede ajustarlos desde su pantalla de edición (vea [Editar un hospital](#editar-un-hospital)).

Pulse **Crear Hospital**. El botón cambia a **Creando...** y, si todo es correcto, el sistema vuelve a la lista de **Hospitales**, donde el nuevo hospital aparece como **Aprovisionando...**.

Debajo de los botones, la sección **Creados Recientemente** muestra los últimos hospitales registrados.

## Aprovisionamiento

Después de pulsar **Crear Hospital**, el registro queda guardado al instante y el sistema prepara en segundo plano el espacio de trabajo del hospital: su base de datos, sus catálogos iniciales y las dos cuentas del paso 3.

```mermaid
stateDiagram-v2
    [*] --> Aprovisionando: Crear Hospital
    Aprovisionando --> Activo: Termina bien
    Aprovisionando --> Error: Falla o no termina en 20 minutos
    Error --> Aprovisionando: Reintentar aprovisionamiento
```

- Si termina bien, el hospital pasa a **Activo** y recibe la notificación "Hospital creado: ...".
- Si falla, pasa a **Error al aprovisionar** y recibe la notificación "Error al aprovisionar: ...". Pase el puntero sobre la etiqueta de estado para ver el detalle del error.
- Si pasan 20 minutos sin que termine, el sistema lo marca como error con el mensaje "El aprovisionamiento no terminó en el tiempo esperado..." y envía la notificación "Aprovisionamiento atascado: ...", para que pueda reintentarlo.

## Reintentar el aprovisionamiento

Use esta opción cuando un hospital quedó en **Error al aprovisionar**.

1. En la lista de **Hospitales**, haga clic en el icono de flechas circulares (**Reintentar aprovisionamiento**) de ese hospital. También puede abrir el hospital con **Editar hospital** y pulsar el botón **Reintentar aprovisionamiento** al final del formulario.
2. Se abre la pantalla **Reintentar aprovisionamiento**. En la parte superior verá el aviso **El aprovisionamiento anterior falló** con el detalle del error.
3. Revise las secciones **Usuario App** (administrador del panel hospitalario) y **Usuario SIGARH**. El **Nombre Completo** y el **Correo Electrónico** ya vienen completados con los datos del intento anterior; puede corregirlos.
4. Ingrese de nuevo la **Contraseña** de cada cuenta. Debe cumplir los mismos requisitos de seguridad.
5. Pulse **Reintentar aprovisionamiento**. El botón cambia a **Encolando...** y el sistema vuelve a la lista, donde el hospital aparece otra vez como **Aprovisionando...**.

!!! note "Nota"
    Las contraseñas no se guardan tras un intento fallido, por eso siempre hay que volver a ingresarlas. Pueden ser las mismas u otras distintas: quedarán como las credenciales iniciales del hospital. El nombre, el nivel y los módulos del hospital no cambian; solo se vuelve a intentar crear su espacio de trabajo y sus cuentas iniciales.

Si el hospital ya no está en error (por ejemplo, otro administrador ya lo reintentó), verá "Este hospital ya no está en estado de error." y el botón **Volver al listado**.

!!! tip "Consejo"
    Si el reintento vuelve a fallar, revise el detalle del error antes de intentar de nuevo. Si el mensaje indica que el sistema no pudo procesar la tarea, avise al soporte técnico.

## Editar un hospital

1. En la lista, haga clic en el lápiz (**Editar hospital**) del hospital. También puede llegar desde el buscador superior.
2. La cabecera muestra el nombre del hospital, su dominio y su estado (**Activo**/**Inactivo**).
3. Recorra los 4 pasos con **Siguiente** y **Anterior**: **Identidad**, **Misión y Visión**, **Módulos App** y **Módulos SIGARH**.
4. En el último paso, pulse **Guardar Cambios** (o **Cancelar** para salir sin guardar).

### Paso Identidad

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Logo del hospital** | No | Igual que al crear el hospital. |
| **Nombre Oficial** | Sí | Nombre del hospital. |
| **Subdominio** | — | Solo lectura. El subdominio no puede modificarse después de la creación. |
| **Nivel del Establecimiento** | No | Lista de niveles activos. Puede dejarse en **— Sin nivel asignado —**. Si el nivel actual del hospital fue desactivado o eliminado, aparece marcado como "(inactivo o inexistente)". |
| **RUC** | No | 11 dígitos. |
| **Teléfono** | No | — |
| **Email** | No | — |
| **Dirección** | No | — |
| **Hospital Activo** | — | Interruptor para activar o desactivar el hospital. |

### Paso Misión y Visión

Campos **Misión**, **Visión** y **Valores**, que se muestran en la página pública del hospital.

### Pasos Módulos App y Módulos SIGARH

Cada paso lista los módulos del catálogo para ese panel, con una casilla por módulo y un contador (activos / total).

- Marque o desmarque las casillas para activar o desactivar módulos en este hospital.
- Use **Buscar módulo...** para filtrar la lista y **Deseleccionar todos** para desmarcar todos los módulos de ese panel.

El sistema respeta las [dependencias obligatorias entre módulos](dependencias-modulos.md):

- Al marcar un módulo que requiere otros, estos se marcan solos y aparece el aviso **Dependencias activadas automáticamente**.
- Al desmarcar un módulo del que otros dependen, esos otros se desmarcan también y aparece el aviso **Módulos desactivados en cascada**.

!!! tip "Consejo"
    Los cambios en módulos se aplican de inmediato al guardar. Desactivar un módulo no elimina los datos ya registrados.

### Panel lateral

- **Resumen**: módulos activos sobre el total, nombre, dominio, nivel, estado y distribución App / SIGARH.
- **Accesos Rápidos**: **Ver Landing**, **Panel Hospitalario** y **Panel SIGARH** (se abren en otra pestaña).
- **Estadísticas**: **Total Módulos**, **Módulos Activos** y **Tasa Activación**.

!!! warning "Importante"
    Si el hospital todavía está aprovisionándose, verá un aviso indicando que algunos datos pueden no estar disponibles. Si el aprovisionamiento falló, en lugar de **Guardar Cambios** solo se muestran **Reintentar aprovisionamiento** y **Cancelar**.

## Activar o desactivar un hospital

- Desde la lista: pulse el icono del ojo (**Activar**) o del ojo tachado (**Desactivar**) en la fila del hospital. El cambio es inmediato.
- Desde la edición: cambie el interruptor **Hospital Activo** y pulse **Guardar Cambios**.

Cada activación o desactivación genera una notificación.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Aprovisionando...** | El sistema está preparando el espacio de trabajo del hospital y sus cuentas iniciales. | Esperar. La lista se actualiza sola. Se puede abrir la edición, pero no activar/desactivar ni abrir sus paneles. |
| **Error al aprovisionar** | La preparación falló o no terminó a tiempo. | Ver el detalle del error y usar **Reintentar aprovisionamiento**. |
| **Activo** | El hospital está listo y en uso. | Editar, ajustar módulos, desactivar, abrir sus paneles. |
| **Inactivo** | El hospital está listo pero deshabilitado. | Editar o volver a activar. |

## Validaciones y mensajes frecuentes

- "El nombre es requerido" / "El subdominio es requerido" — complete el campo indicado.
- "Usa solo letras, números y guiones" — el subdominio tiene caracteres no permitidos o empieza/termina con guion.
- "Este subdominio está reservado" — los subdominios www, api, his-erp y admin no se pueden usar.
- "Ya existe un hospital con el dominio '...'" o "El subdominio genera un nombre de base ya registrado" — elija otro subdominio.
- "El correo no es válido" — revise el formato del correo.
- "Debe ser distinto al correo SIGARH" / "Debe ser distinto al correo del Administrador" / "Los usuarios App y SIGARH deben usar correos diferentes" — las dos cuentas iniciales necesitan correos distintos.
- "La contraseña no cumple los requisitos mínimos" / "No cumple los requisitos mínimos" — revise la lista de requisitos debajo del campo.
- "Las contraseñas no coinciden" / "Confirma la contraseña" — repita exactamente la misma contraseña.
- "El nivel hospitalario no existe o está inactivo" — elija un nivel activo.
- "Faltan módulos requeridos: ..." — algún módulo marcado necesita otro módulo que no está activo. Active los módulos indicados.
- "Módulos inexistentes o inactivos: ..." — algún módulo fue desactivado en el catálogo. Quítelo o actívelo antes en [Catálogo de módulos](catalogo-modulos.md).
- "Los datos generales se guardaron, pero los módulos no: ..." — la identidad sí se guardó; corrija el problema indicado y vuelva a guardar los módulos.
- "Selecciona una imagen PNG, JPG o WebP de hasta 2 MB." / "No se pudo leer la imagen. Prueba con otro archivo de hasta 16 megapíxeles." — el logo no cumple el formato o tamaño permitido.
- "Solo se puede reintentar un hospital que quedó en estado de error" — el hospital ya no está en error.
- "No se pudo encolar el reintento. Intenta nuevamente en unos minutos." — el sistema no pudo iniciar el reintento; espere unos minutos e intente otra vez.
