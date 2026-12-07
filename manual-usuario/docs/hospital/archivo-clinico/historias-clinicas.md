# Historias Clinicas

En esta pantalla se busca cualquier historia clínica del hospital para ver dónde se encuentra, si está digitalizada, descargarla en PDF y abrir sus datos de digitalización y traslados.

**Ruta de menú:** Portal Hospital › Archivo Clinico › Historias Clinicas
**Permiso necesario:** módulo *Archivo Clínico* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Historias clínicas** y tiene el botón **Actualizar** en la cabecera, que vuelve a cargar la lista.

**Filtros:**

| Filtro | Descripción |
|---|---|
| **Paciente, documento o N.° de HC** | Escriba nombres, apellidos, número de documento o número de historia. También encuentra la historia por un número de HC anterior (si la historia fue renumerada). Puede escribir varias palabras: se muestran las historias que coinciden con todas. |
| **Ubicación actual** | Escriba parte del nombre de la ubicación (por ejemplo, "archivo" o "consultorio"). Déjelo vacío para ver todas. |
| **Digitalización** | **Todas**, **Digitalizadas** o **Sin digitalizar**. |

Botones de los filtros: **Buscar** aplica los filtros; **Limpiar** los borra y vuelve a mostrar todas las historias.

**Tabla de resultados.** Encima de la tabla se indica cuántas historias se encontraron (por ejemplo, "120 historias encontradas"). Se muestran 20 por página, ordenadas por número de HC; use **Anterior** y **Siguiente** para cambiar de página.

| Columna | Qué muestra |
|---|---|
| **N.° de HC** | Número de la historia clínica. |
| **Paciente** | Apellidos y nombres, y debajo el tipo y número de documento (o "Sin documento"). |
| **Ubicación** | Dónde se encuentra la historia física en este momento. |
| **Digitalización** | **Digitalizada** o **Sin digitalizar**. |
| **Acciones** | Botones **Ficha PDF**, **HC completa**, **Ver**, **Digitalización** y **Marcar** / **Desmarcar**. |

## Buscar una historia clínica

1. Escriba el nombre, documento o número de HC en **Paciente, documento o N.° de HC**.
2. Si lo necesita, complete **Ubicación actual** o elija una opción en **Digitalización**.
3. Haga clic en **Buscar**.

Si no hay coincidencias, la tabla muestra "No se encontraron historias con estos filtros."

## Descargar la historia en PDF

En la fila de la historia, haga clic en uno de estos botones:

- **Ficha PDF:** descarga solo la identificación del paciente, los datos del establecimiento (IPRESS) y las observaciones de la historia.
- **HC completa:** descarga además los antecedentes del paciente, las atenciones de Consulta Externa y la información complementaria registrada en el sistema (emergencias, hospitalizaciones, laboratorio, imágenes, recetas, interconsultas, referencias y otros registros clínicos).

Mientras se genera el archivo aparece "Preparando el PDF…". Al terminar se muestra "PDF descargado. Contiene información confidencial del paciente."

!!! info "Normativa"
    El PDF sigue la estructura de la **NTS N° 139-MINSA/2018/DGAIN — Gestión de la Historia Clínica**: cada hoja lleva el nombre del paciente y su número de HC. Si un dato exigido no está registrado en el sistema, se imprime como "No registrado".

!!! warning "Importante"
    Cada descarga de PDF queda registrada en la auditoría del hospital. Guarde e imprima estos archivos solo cuando sea necesario.

## Ver el detalle y los traslados

Haga clic en **Ver** en la fila de la historia. Debajo de la tabla se abre un panel con el número de HC, el nombre del paciente y su **Ubicación actual**, el formulario para registrar un traslado y el **Historial de movimientos**. Para cerrarlo, haga clic en **Cerrar detalle**.

El registro de traslados se explica en [Movimientos de H.C.](movimientos-hc.md).

## Marcar o desmarcar una historia como digitalizada

El botón **Marcar** cambia el estado de la historia a **Digitalizada**; si ya lo está, el botón dice **Desmarcar** y la vuelve a **Sin digitalizar**.

1. Ubique la historia en la tabla.
2. Haga clic en **Marcar** (o **Desmarcar**).
3. El sistema muestra "Estado de digitalización actualizado."

!!! tip "Consejo"
    No es necesario marcar a mano una historia cuyas hojas importa desde **Digitalización**: al importar al menos un documento, el sistema la marca como **Digitalizada** automáticamente.

## Importar y consultar la digitalización

Haga clic en **Digitalización** en la fila de la historia. Se abre un panel lateral con el nombre del paciente, su número de HC y su documento. Desde ahí puede:

- Traer las hojas escaneadas con **Importar digitalización**.
- Buscar dentro del texto de los documentos.
- Ver cada hoja escaneada junto con su texto reconocido.

El procedimiento completo se explica en [HC Electronica](hc-electronica.md#importar-la-digitalizacion).

## Validaciones y mensajes frecuentes

- "No se encontraron historias con estos filtros." — No hay historias que cumplan los filtros. Revise lo escrito o haga clic en **Limpiar**.
- "Historia clínica no encontrada" — La historia ya no está disponible. Haga clic en **Actualizar**.
- "No se pudo completar la operación. Intenta nuevamente." — Ocurrió un problema al comunicarse con el sistema. Vuelva a intentarlo.
