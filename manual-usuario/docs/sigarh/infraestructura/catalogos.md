# Catalogos

Registra los valores (opciones) que aparecen en las listas desplegables de otros formularios del sistema. Cada opción pertenece a una **Categoría**, que indica a qué lista corresponde.

**Ruta de menú:** SIGARH › Infraestructura › Catalogos
**Permiso necesario:** módulo *Infraestructura*, submódulo *Catálogos*, habilitado en su perfil.

!!! note "Nota"
    Crear una opción no agrega funciones nuevas al sistema: solo añade un valor a una lista que ya existe. Las opciones inactivas no aparecen en los selectores.

## Vista general de la pantalla

La pantalla se titula **Catálogos** ("Opciones de las listas desplegables del sistema"). Arriba a la derecha está el botón **Nueva Opción**.

### Indicadores

| Indicador | Qué muestra |
|---|---|
| **Total Opciones** | Número total de opciones registradas. |
| **Categorías con datos** | Cuántas categorías tienen al menos una opción. |
| **Activas** | Opciones activas. |
| **Inactivas** | Opciones inactivas. |

### Filtros

- Buscador **Buscar por nombre o codigo...**
- Selector de categoría (**Todas las categorías** o una en particular).
- Al lado se muestra el número de resultados y, si aplicó algún filtro, el botón **Limpiar**.

### Tabla

| Columna | Contenido |
|---|---|
| **Categoría** | Lista a la que pertenece la opción. |
| **Código** | Código técnico opcional (o "-"). |
| **Nombre** | Texto que verán los usuarios en la lista. |
| **Descripción** | Explicación adicional (o "-"). |
| **Orden** | Posición de la opción dentro de su lista. |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | El icono del lápiz (**Editar**) y el icono de la papelera (**Eliminar**). |

Al pie de la tabla puede elegir cuántas filas ver **Por página** (10, 25 o 50) y moverse con **Anterior** y **Siguiente**.

## Categorías disponibles

El selector **Categoría** ofrece una lista fija de categorías. Se muestran con la primera letra de cada palabra en mayúscula:

**Tipos Documento**, **Tipos Servicio**, **Modalidades Atencion**, **Estados Cita**, **Tipos Diagnostico**, **Tipos Alta**, **Procedencia Emergencia**, **Tipos Grupo Ocupacional**, **Metodos Pago**, **Tipos Producto**, **Estados Emergencia**, **Estados Comprobante**, **Destino Atencion**, **Tipos Comprobante**, **Tipos Cama**, **Tipos Cupo Cita** y **Puntos Llamado**.

Las categorías que hoy alimentan formularios del sistema son:

| Categoría | Formulario que la usa |
|---|---|
| **Tipos Cama** | Campo **Tipo de cama** al crear o editar una [cama](../infraestructura-hospitalaria/camas.md) y al **Generar camas** desde una [sala](../infraestructura-hospitalaria/salas.md). |
| **Tipos Producto** | Campo **Tipo de producto** de [Medicamentos e Insumos](../config-farmacia/medicamentos-e-insumos.md). |
| **Tipos Grupo Ocupacional** | Formulario de Grupos Ocupacionales (SIGARH › Mantenimiento). |

## Registrar una opción nueva

1. Haga clic en **Nueva Opción**.
2. En **Categoría**, elija la lista a la que pertenece la opción.
3. Escriba el **Nombre** tal como quiere que lo vean los usuarios.
4. Si lo necesita, complete **Código**, **Orden** y **Descripcion**.
5. Deje encendido el interruptor **Opción Activa** para que la opción aparezca en los selectores.
6. Haga clic en **Crear Opción**. Para registrar varias opciones seguidas, use **Crear y otro**: el formulario se limpia y conserva la categoría elegida.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Categoría** | Sí | Lista a la que pertenece la opción. |
| **Nombre** | Sí | Texto visible para el usuario. Máximo 100 caracteres. |
| **Código** | No | Identificador técnico. Máximo 20 caracteres. |
| **Orden** | No | Número entero desde 0. Define la posición de la opción en la lista. |
| **Estado** (**Opción Activa**) | No | Encendido por defecto. |
| **Descripcion** | No | Explicación adicional. Máximo 255 caracteres. |

A la derecha del formulario verá un **Resumen** con los datos que va ingresando.

!!! tip "Consejo"
    Use el campo **Orden** para controlar cómo se listan las opciones en los formularios que las consumen. Los módulos recuperan las opciones activas ordenadas por este número.

## Editar una opción

1. En la tabla, haga clic en el icono del lápiz (**Editar**) de la opción.
2. Modifique los datos. Si cambia la **Categoría**, la opción pasa a otra lista.
3. Haga clic en **Guardar Cambios**.

Para dejar de ofrecer una opción sin borrarla, apague el interruptor **Opción Activa** y guarde.

## Eliminar una opción

1. Haga clic en el icono de la papelera (**Eliminar**).
2. Confirme el mensaje "Eliminar la opción ...?".

!!! warning "Importante"
    La eliminación no se puede deshacer. Si la opción ya se usó en registros anteriores, es preferible desactivarla.

## Validaciones y mensajes frecuentes

- "La categoría es requerida" — Elija una categoría antes de guardar.
- "El nombre es requerido" — Complete el campo **Nombre**.
- "No se pudo cargar la opción" — No se pudieron leer los datos al abrir la edición. Vuelva a la lista e inténtelo de nuevo.
- "No se pudo eliminar" — El sistema rechazó la eliminación. Desactive la opción en su lugar.
