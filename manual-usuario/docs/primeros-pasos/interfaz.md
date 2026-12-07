# La interfaz del sistema

Los tres portales comparten la misma forma de trabajo: un **menú lateral** a la
izquierda, una **cabecera** arriba y el **área de trabajo** al centro. Esta página
describe esos elementos y los componentes que encontrará en casi todas las pantallas:
tablas, formularios, ventanas de confirmación y mensajes.

## Vista general de la pantalla

| Zona | Qué contiene |
|---|---|
| **Menú lateral** (izquierda) | El acceso al **Escritorio**, los grupos de módulos a los que usted tiene acceso, su nombre y correo, y el botón **Cerrar sesión**. |
| **Cabecera** (arriba) | El botón para contraer o expandir el menú, un saludo según la hora (**Buenos días**, **Buenas tardes** o **Buenas noches**), el cuadro de búsqueda, la campana de avisos y el menú de usuario. |
| **Área de trabajo** (centro) | La pantalla que usted abrió desde el menú. |

## El menú lateral

### Grupos y opciones

El menú está organizado en **grupos** (por ejemplo, **Admisión**, **Farmacia**,
**Recursos Humanos**). Cada grupo contiene las **opciones** (pantallas) de ese módulo.

1. Haga clic en el nombre del grupo para desplegarlo. La flecha a la derecha cambia de
   dirección.
2. Haga clic en la opción que necesita.
3. La opción en la que está trabajando queda **resaltada** y su grupo se mantiene
   abierto.

Para que el menú sea más fácil de recorrer, en el **Portal Hospital** y en **SIGARH**
solo se mantiene **un grupo abierto a la vez**: al abrir otro grupo, el anterior se
cierra.

En **SIGARH** algunos grupos tienen **subgrupos** que también se despliegan con un
clic; por ejemplo, dentro de **Movimientos** están **Cambio de Turno** y **Papeletas**.

En **Admin Central** los grupos (**Administración global**, **Administración de
módulos**, **Reportes del sistema**, **Auditorías**) se muestran siempre abiertos.

!!! note "Nota"
    El menú solo muestra los grupos y opciones a los que usted tiene acceso. Si un
    compañero ve opciones que usted no ve, es por los permisos de su cuenta. Vea
    [Permisos y módulos](permisos-y-modulos.md).

### Contraer y expandir el menú

En la cabecera, a la izquierda, está el botón para contraer el menú (icono de doble
flecha) o expandirlo (icono de tres rayas).

- **Menú expandido:** muestra iconos y nombres.
- **Menú contraído:** muestra solo iconos, para dejar más espacio al área de trabajo.
  En el Portal Hospital, al pasar el cursor sobre el icono de un grupo aparece su
  nombre.

En el **Portal Hospital** puede hacer que el menú empiece siempre contraído con la
preferencia **Menú lateral compacto**. Vea [Mi perfil y ajustes](perfil-y-ajustes.md).

### Pie del menú

Al pie del menú lateral aparecen sus iniciales, su nombre y su correo, y el botón
**Cerrar sesión**. En **SIGARH**, al hacer clic en su nombre se abre **Mi Perfil**.

## La cabecera

### Búsqueda

- En **Admin Central**, el cuadro **Buscar hospitales, cuentas admin...** busca
  mientras usted escribe (a partir de 2 letras) y muestra los resultados agrupados en
  **Hospitales** y **Cuentas admin**. Haga clic en un resultado para abrirlo, o pulse
  **Enter** para abrir el primero. Si no hay coincidencias verá
  "**Sin resultados para "…"**".
- En el **Portal Hospital** y en **SIGARH**, para llegar a una pantalla use el menú
  lateral. Dentro de cada pantalla encontrará sus propios filtros de búsqueda (vea
  [Tablas, filtros y paginación](#tablas-filtros-y-paginacion)).

### Avisos (icono de la campana)

| Portal | Qué muestra la campana |
|---|---|
| **Portal Hospital** | **Pendientes de hoy**: un resumen de trabajo pendiente según sus módulos, por ejemplo citas por atender hoy, emergencias en atención, órdenes de laboratorio pendientes o recetas pendientes. Haga clic en un pendiente para ir a la pantalla correspondiente. Si no hay nada, verá "**Sin pendientes por ahora.**" |
| **SIGARH** y **Admin Central** | **Notificaciones** del sistema. Las no leídas aparecen resaltadas y el número rojo sobre la campana indica cuántas hay. Al hacer clic en una notificación se marca como leída y, si corresponde, se abre la pantalla relacionada. Use **Marcar todas leídas** para limpiar el contador y **Cargar más** para ver notificaciones anteriores. |

El contador de la campana se actualiza solo, aproximadamente cada 45 segundos.

### Ayuda

- En **SIGARH**, el icono del signo de interrogación (**Ayuda**) abre la página de
  soporte en una pestaña nueva.

### Menú de usuario y ajustes

- En el **Portal Hospital** y en **SIGARH**, haga clic en su nombre o sus iniciales
  (arriba a la derecha) para ver **Mi Perfil** y **Cerrar Sesión**.
- En el **Portal Hospital**, el icono del engranaje (**Ajustes del panel
  hospitalario**) abre la pantalla **Ajustes**.
- En **Admin Central**, el icono del engranaje (**Configuración**) muestra **Mi Perfil**
  y **Cerrar Sesión**. Además, la cabecera muestra el nombre de la pantalla en la que
  está.

Para cerrar un menú desplegable, haga clic fuera de él (en SIGARH también puede pulsar
la tecla **Esc**).

## Tablas, filtros y paginación

Las pantallas de consulta muestran la información en tablas. Aunque cada pantalla
tiene sus propias columnas, el funcionamiento es similar:

- **Búsqueda y filtros:** encima de la tabla hay un cuadro de búsqueda (por ejemplo,
  "**Buscar perfil por nombre...**") y, en muchas pantallas, filtros por estado como
  **Activos** e **Inactivos**. El botón **Limpiar** aparece cuando hay un filtro
  aplicado y lo quita.
- **Acciones por fila:** en la columna **Acciones** hay iconos, por ejemplo el lápiz
  (**Editar**) o la papelera (**Eliminar**). Si no tiene permiso para una acción, el
  icono aparece deshabilitado y, al pasar el cursor, se indica el permiso que falta.
- **Estados vacíos y errores:** si no hay registros verá un mensaje como "**Sin
  perfiles registrados**"; si la carga falla, aparece un botón **Reintentar**.

Según la pantalla, los registros se recorren de una de estas formas:

| Forma | Cómo se usa |
|---|---|
| **Cargar más** | Al pie de la tabla se indica "**Mostrando X de Y**". Haga clic en **Cargar más** para añadir los siguientes registros a la lista. |
| **Anterior / Siguiente** | Use **Anterior** y **Siguiente** para pasar de página. |
| **Paginación completa** | Al pie se indica "**Mostrando X–Y de Z**". Elija cuántos registros ver en **Por página**, y use los botones de primera página, **Anterior**, **Siguiente** y última página. En el centro se indica "**Página N de M**". |

!!! tip "Consejo"
    En el **Portal Hospital** puede activar **Tablas compactas** para ver más filas a la
    vez en pantallas grandes. Vea [Mi perfil y ajustes](perfil-y-ajustes.md).

## Formularios

Los formularios para crear o editar registros siguen el mismo diseño:

- Los campos se agrupan en **tarjetas** con un título y una breve descripción.
- Los campos **obligatorios** llevan un asterisco rojo (**\***) junto a su nombre.
- Si un campo tiene un error, se marca en rojo y debajo aparece el motivo (por ejemplo,
  "**El nombre es requerido**").
- Si el error viene del servidor, aparece un recuadro rojo en la parte superior de la
  tarjeta con el mensaje.
- En muchas pantallas, a la derecha hay recuadros de **Información** y **Consejo** con
  ayuda sobre ese formulario.

Botones habituales al pie del formulario:

| Botón | Qué hace |
|---|---|
| **Guardar** (o un texto equivalente, como **Guardar Cambios**) | Guarda la información. Mientras se guarda muestra **Guardando...** y no se puede volver a pulsar. |
| **Crear y otro** | (En algunas pantallas.) Guarda el registro y deja el formulario listo para crear otro. |
| **Cancelar** | Sale del formulario sin guardar. |

## Ventanas de confirmación

Antes de una acción importante, el sistema muestra una ventana para que usted confirme.

- El título suele ser **Confirmar acción**. Si la acción es irreversible o destructiva
  (eliminar, quitar, desactivar, anular, borrar), el título es **Confirmar
  eliminación**, aparece un icono de advertencia y el botón de aceptar es rojo
  (**Sí, continuar**).
- Haga clic en **Aceptar** (o **Sí, continuar**) para continuar, o en **Cancelar** para
  no hacer nada.
- También puede pulsar **Enter** para aceptar o **Esc** para cancelar. Hacer clic fuera
  de la ventana equivale a cancelar.

Algunas acciones piden además un dato, por ejemplo un motivo de anulación. En ese caso
la ventana se titula **Ingrese la información** (o un título propio de la acción) y
muestra un campo para escribir. Si el campo admite varias líneas, **Enter** agrega una
línea nueva; para aceptar use el botón o **Ctrl + Enter**.

## Ventanas emergentes

Algunas pantallas abren formularios o detalles en una ventana sobre la pantalla. Para
cerrarla, haga clic en la **X** (**Cerrar**) de la esquina superior derecha, pulse
**Esc** o haga clic fuera de la ventana.

## Mensajes y notificaciones en pantalla

| Tipo | Dónde aparece | Ejemplo |
|---|---|---|
| **Aviso emergente** | Una pequeña tarjeta que aparece unos segundos y desaparece sola. | **Login exitoso** al ingresar al sistema. |
| **Mensaje de éxito** | Recuadro verde en la propia pantalla. | "**Perfil actualizado correctamente**". |
| **Mensaje de error** | Recuadro rojo en la pantalla o en la tarjeta del formulario. | "**No se pudo guardar el perfil**". |
| **Advertencia** | Recuadro ámbar. | El aviso de cierre de sesión no confirmado. |

!!! tip "Consejo"
    Lea siempre el mensaje completo: la mayoría indica qué falta o qué corregir.

## Uso en celular o tableta

El sistema se adapta a pantallas pequeñas:

- **Admin Central:** el menú lateral se oculta. Ábralo con el botón de tres rayas
  (**Abrir menú**) y ciérrelo con la **X** (**Cerrar menú**), tocando fuera del menú o
  eligiendo una opción. El cuadro de búsqueda no se muestra en pantallas muy angostas.
- **SIGARH:** en el celular el menú empieza contraído (solo iconos). Al expandirlo se
  superpone a la pantalla con un fondo oscuro; toque el fondo para cerrarlo.
- **Portal Hospital:** use el botón de la cabecera para contraer el menú y ganar
  espacio. Puede activar **Menú lateral compacto** en **Ajustes** para que empiece
  siempre contraído.

En pantallas pequeñas se ocultan el saludo y su nombre en la cabecera; se mantienen
sus iniciales para abrir el menú de usuario.
