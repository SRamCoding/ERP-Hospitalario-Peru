# Niveles hospitalarios

Los niveles hospitalarios representan las categorías de complejidad de los establecimientos (por ejemplo, los niveles MINSA I-1, II-1, III-1). Cada nivel tiene un código, un color y una lista de **módulos por defecto** que se activan automáticamente al crear un hospital de ese nivel.

**Ruta de menú:** Admin Central › Administración de módulos › Niveles hospitalarios
**Permiso necesario:** cuenta del panel Admin Central. Para crear, editar, activar/desactivar o eliminar se necesita una cuenta **sin** acceso de solo lectura.

## Vista general de la pantalla

La cabecera muestra el título **Niveles Hospitalarios** ("Niveles MINSA con sus modulos por defecto") y el botón **Nuevo Nivel**.

Indicadores: **Total Niveles**, **Activos**, **Inactivos** y **Modulos Configurados** (suma de módulos por defecto de todos los niveles).

### Filtros

- **Buscar nivel...**: filtra por código o nombre.
- Botones **Todos**, **Activos** e **Inactivos**, con su cantidad.
- **Limpiar**: quita los filtros.

### Tabla

| Columna | Contenido |
|---|---|
| **Codigo** | Código del nivel, con su color. |
| **Nombre** | Nombre del nivel. |
| **Modulos** | Total de módulos por defecto y el desglose **App** / **SIGARH**, con una barra de proporción. |
| **Orden** | Posición en que se muestra el nivel en las listas. |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | Lápiz (**Editar nivel**), ojo/ojo tachado (**Activar**/**Desactivar**) y papelera (**Eliminar nivel**). |

Haga clic en cualquier parte de una fila para abrir la edición del nivel.

## Crear un nivel

El registro se hace en 3 pasos: **Información Básica**, **Módulos App** y **Módulos SIGARH**. A la derecha se muestran los paneles **Guía Rápida**, **Resumen** y **Consejos**.

1. Haga clic en **Nuevo Nivel**. Se abre **Configurar Nivel Hospitalario**.
2. Complete el paso **Información Básica** y pulse **Siguiente**.
3. En **Módulos App**, haga clic sobre cada módulo que quiera incluir (se marca con un visto). Use **Seleccionar todos** o **Limpiar** para marcar o desmarcar todos. El contador indica cuántos lleva seleccionados.
4. Pulse **Siguiente** y haga lo mismo en **Módulos SIGARH**.
5. Pulse **Crear Nivel** para guardar y volver a la lista, o **Crear y otro** para guardar y empezar otro nivel en blanco. Use **Anterior** para retroceder o **Cancelar** para salir sin guardar.

### Información Básica

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Código MINSA** | Sí | Código del nivel, por ejemplo III-1. Máximo 10 caracteres. No puede repetirse. |
| **Nombre** | Sí | Nombre del nivel, por ejemplo Hospital Nacional. |
| **Descripción** | No | Texto opcional; se muestra en la tarjeta del nivel al crear un hospital. |
| **Color Identificador** | Sí | Color con que se distingue el nivel. Puede elegirlo con el selector o escribir el código del color. |
| **Orden de Visualización** | No | Número que define el orden en las listas (menor primero). Por defecto 99. |
| **Activo** | — | Interruptor. Solo los niveles activos pueden elegirse al crear o editar un hospital. |

Debajo se ve una **Vista previa de la etiqueta** con el código, el nombre y el color elegidos.

!!! tip "Consejo"
    Use los códigos MINSA estándar para facilitar la identificación, y seleccione solo los módulos necesarios para cada nivel. Puede ajustar la configuración más tarde.

## Editar un nivel

1. Pulse el lápiz (**Editar nivel**) o haga clic en la fila.
2. Se abre **Editar Nivel Hospitalario** con los mismos 3 pasos y campos que al crear.
3. Pulse **Guardar Cambios** en el último paso.

En el panel lateral encontrará:

- **Información del Nivel**: código, nombre y estado.
- **Resumen de Configuración**: módulos App y SIGARH seleccionados y el total. El botón **Restaurar original** deshace los cambios en la selección de módulos y vuelve a la que tenía el nivel al abrirlo.
- **Distribución**: proporción de módulos App y SIGARH.
- **Acciones Rápidas**: saltan directamente a **Información Básica**, **Módulos App** o **Módulos SIGARH**.

!!! note "Nota"
    Cambiar los módulos por defecto de un nivel solo afecta a los hospitales que se creen después. Los hospitales existentes conservan sus módulos; para cambiarlos, edite cada hospital en [Hospitales](hospitales.md#editar-un-hospital).

## Activar, desactivar o eliminar un nivel

- **Activar / Desactivar**: pulse el ojo o el ojo tachado en la fila, o cambie el interruptor **Activo** en la edición.
- **Eliminar**: pulse la papelera (**Eliminar nivel**) y confirme con **Eliminar** en la ventana **Confirmar Eliminacion**. Esta acción no se puede deshacer.

!!! warning "Importante"
    Si algún hospital usa el nivel, el sistema no permite desactivarlo, eliminarlo ni cambiarle el código. Asigne antes otro nivel activo a esos hospitales, o cree un nivel nuevo con el código deseado.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Activo** | El nivel puede elegirse al crear o editar un hospital. | Editar, desactivar (si ningún hospital lo usa). |
| **Inactivo** | El nivel no aparece para elegir. | Editar, activar o eliminar (si ningún hospital lo usa). |

## Validaciones y mensajes frecuentes

- "El código es requerido" / "El nombre es requerido" / "El color es requerido" — complete el campo indicado.
- "Ya existe un nivel con el código '...'" — use otro código.
- "No se puede desactivar: N hospital(es) usan el nivel '...'. Asígnales otro nivel activo primero." — cambie el nivel de esos hospitales antes.
- "No se puede eliminar: N hospital(es) usan el nivel '...'. Desactívalo en su lugar." — el nivel está en uso.
- "No se puede cambiar el código: N hospital(es) usan el código '...'. Crea un nivel nuevo en su lugar." — cree un nivel nuevo con el código deseado.
- "No se pudo crear el nivel" / "No se pudo guardar el nivel" — inténtelo de nuevo.
