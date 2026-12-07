# Examenes de Laboratorio

Catálogo de los exámenes de laboratorio clínico que ofrece el hospital, con su categoría, tipo de muestra, tiempo de resultado y precio.

**Ruta de menú:** SIGARH › Laboratorio › Examenes de Laboratorio
**Permiso necesario:** módulo *Laboratorio* de SIGARH, submódulo *Exámenes de Laboratorio*, habilitado en su perfil.

## Quién lo usa

- Jefatura o coordinación del laboratorio clínico, que mantiene el catálogo de exámenes y sus precios.

## Qué depende de esta configuración

Solo los exámenes marcados como **Activo** se ofrecen en el Portal Hospital:

| Dónde | Uso |
|---|---|
| Portal Hospital › Consulta Externa (atención médica) | El médico busca y solicita los exámenes de este catálogo en sus [órdenes clínicas](../../hospital/consulta-externa/ordenes-clinicas.md). |
| Portal Hospital › Laboratorio | [Ordenes de Laboratorio](../../hospital/laboratorio/ordenes-de-laboratorio.md) y [Movimientos](../../hospital/laboratorio/movimientos.md) usan los exámenes del catálogo. En los movimientos, el precio de cada examen se toma de este catálogo, salvo que se indique otro, y se copian el código, el nombre, el tipo de muestra y los valores de referencia. |

!!! note "Nota"
    El precio de los exámenes de laboratorio **no** viene del [Tarifario](../config-financiera/tarifario.md): viene del campo **Precio (S/.)** de este catálogo.

## Vista general de la pantalla

La pantalla se titula **Exámenes de Laboratorio** ("Catálogo de exámenes de laboratorio clínico"). Arriba a la derecha está el botón **Nuevo Examen**.

- Buscador **Buscar por nombre o código...**
- Selector de categoría (**Todas las categorías** o una de las categorías ya usadas en el catálogo).

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del examen. |
| **Código** | Código (o "—"). |
| **Categoría** | Categoría (o "—"). |
| **Muestra** | Tipo de muestra (o "—"). |
| **Precio (S/.)** | Precio con dos decimales. |
| **Activo** | Visto verde si está activo; aspa gris si no. |
| (última columna) | Enlace **Editar**. |

La lista carga 50 exámenes a la vez. Al pie verá "Mostrando N de N exámenes" y el botón **Cargar más** si hay más.

## Registrar un examen

1. Haga clic en **Nuevo Examen**.
2. Complete los datos.
3. Haga clic en **Guardar**. Para salir sin grabar, use **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre del Examen** | Sí | Nombre del examen. |
| **Código** | No | Código interno. |
| **Categoría** | No | **HEMATOLOGÍA**, **BIOQUÍMICA**, **MICROBIOLOGÍA**, **INMUNOLOGÍA**, **UROANÁLISIS**, **PARASITOLOGÍA**, **ENDOCRINOLOGÍA**, **TOXICOLOGÍA** u **OTROS**. |
| **Tipo de Muestra** | No | **SANGRE**, **ORINA**, **HECES**, **ESPUTO**, **LÍQUIDO CEFALORRAQUÍDEO** u **OTROS**. |
| **Tiempo de Resultado (horas)** | No | Número igual o mayor que 0. Por ejemplo, 24. |
| **Precio (S/.)** | No | Número igual o mayor que 0 (por defecto 0). |
| **Valores de Referencia / Instrucciones** | No | Rangos normales o indicaciones para el paciente. |
| **Requiere ayuno** | No | Marque la casilla si el paciente debe ir en ayunas. |
| **Activo** | No | Marcada por defecto. |

## Editar un examen

1. Haga clic en **Editar** en la fila del examen.
2. Cambie los datos.
3. Haga clic en **Guardar cambios**.

Para dejar de ofrecer un examen, desmarque **Activo** y guarde. Los exámenes inactivos no se pueden solicitar en nuevas órdenes ni movimientos.

## Validaciones y mensajes frecuentes

- "Error al guardar" — Revise que el **Nombre del Examen** esté completo y que el precio y las horas no sean negativos.
- "Error al cargar los exámenes" — Haga clic en **Reintentar**.
- "No hay exámenes registrados" — No hay exámenes que coincidan con la búsqueda o la categoría elegida.
