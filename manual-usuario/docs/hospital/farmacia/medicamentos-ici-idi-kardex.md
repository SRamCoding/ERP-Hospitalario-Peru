# Medicamentos, ICI Diario, IDI Diario y Kardex - PDF

Cuatro opciones del menú muestran listados basados en los movimientos confirmados de farmacia y almacén (ingresos, salidas, dispensaciones y ventas) de un rango de fechas. Todas comparten la misma pantalla y permiten descargar el resultado en **PDF** o **CSV**.

**Ruta de menú:** Portal Hospital › Farmacia › Medicamentos / ICI Diario / IDI Diario / Kardex - PDF
**Permiso necesario:** módulo *Farmacia* habilitado en su perfil.

## Qué muestra cada opción

| Opción del menú | Contenido |
|---|---|
| **Medicamentos** | Detalle de todas las líneas de movimientos confirmados del periodo: fecha, número de movimiento, tipo (INGRESO o SALIDA), concepto, código, medicamento, lote, vencimiento, cantidad, precio y total. |
| **Kardex - PDF** | El mismo detalle de líneas de movimiento del periodo, pensado para descargarlo en PDF. |
| **IDI Diario** | Solo las líneas de **salida** del periodo (distribuciones, dispensaciones, ventas, mermas, etc.). |
| **ICI Diario** | Resumen por medicamento: total de **ingresos**, total de **salidas** y valor de las salidas en el periodo. |

Solo se consideran movimientos en estado **CONFIRMADO**.

## Vista general de la pantalla

- **Almacén / farmacia**, fechas desde y hasta (al abrir, ambas con la fecha de hoy), cuadro **Documento, receta o producto** y botón **Buscar**.
- Botones **PDF** y **CSV** para descargar el listado.
- Tabla de resultados con las columnas **Código**, **Medicamento**, **Almacén**, **Lote**, **Vencimiento**, **Cantidad** y **Valor**.

!!! warning "Importante"
    En estas cuatro opciones solo se aplican las **fechas**. El almacén y el texto de búsqueda no filtran el resultado: se incluyen todos los almacenes y farmacias del hospital.

!!! note "Nota"
    La tabla en pantalla muestra solo las columnas comunes a todos los listados de Farmacia, por lo que algunas celdas pueden aparecer vacías (por ejemplo, **Almacén** y **Valor**, o los totales de ingresos y salidas del **ICI Diario**). Para ver todos los datos, descargue el **PDF** o el **CSV**.

## Generar el listado

1. Abra la opción del menú que necesita.
2. Indique la fecha inicial y la fecha final. Para un listado diario, deje la misma fecha en ambos campos.
3. Haga clic en **Buscar** para ver el resultado en pantalla.

## Descargar en PDF o CSV

1. Con las fechas elegidas, haga clic en **PDF** o en **CSV**.
2. El archivo se abre en una pestaña nueva del navegador.

- El **PDF** sale en hoja A4 horizontal, con el logo y nombre del hospital, el título "Farmacia · *NOMBRE DE LA OPCIÓN*", una tabla con todas las columnas y el pie "Farmacia - Documento generado por el sistema" con el número de página. Si no hay datos, indica "Sin registros para estos filtros."
- El **CSV** contiene las mismas columnas y se puede abrir en Excel u otra hoja de cálculo.

## Validaciones y mensajes frecuentes

- "No hay registros con estos filtros." — No hubo movimientos confirmados en esas fechas. Amplíe el rango.
- "No se pudo cargar la información" — Ocurrió un error al consultar. Vuelva a hacer clic en **Buscar**.
