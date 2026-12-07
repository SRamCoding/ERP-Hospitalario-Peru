# Externos

Este informe resume las referencias que el hospital emitió hacia otros establecimientos en un rango de fechas: cuántas hay en cada estado y cuánto tardó la contrarreferencia.

**Ruta de menú:** Portal Hospital › Informes › Externos
**Permiso necesario:** módulo *Informes* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Externos**. Tiene los filtros **Desde** y **Hasta** y los botones **CSV** y **Buscar**.

**Tarjetas de resumen:**

- **Referencias emitidas:** total de referencias creadas en el rango.
- **Promedio días a contrarreferencia:** promedio de días entre la emisión de la referencia y su contrarreferencia. Muestra "—" si ninguna fue contrarreferida.
- Una tarjeta por cada estado de las referencias del rango (por ejemplo, **enviada**, **aceptada**, **rechazada**, **contrarreferida**) con su cantidad.

**Tabla de referencias** (de la más reciente a la más antigua):

| Columna | Qué muestra |
|---|---|
| **N.° referencia** | Número de la referencia. |
| **Fecha** | Fecha y hora de emisión. |
| **Destino** | Establecimiento de destino, o "No especificado". |
| **Especialidad** | Especialidad de destino, o "—". |
| **Estado** | Estado actual de la referencia. |
| **Contrarreferencia** | Fecha de la contrarreferencia, o "—". |
| **Días** | Días entre la emisión y la contrarreferencia, o "—". |

Si no hay referencias en el rango, aparece "Sin referencias en este rango."

## Consultar el informe

1. Elija las fechas **Desde** y **Hasta**.
2. Haga clic en **Buscar**.
3. Para descargar el detalle, haga clic en **CSV**. Se descarga el archivo `externos.csv`.

!!! note "Nota"
    Este informe solo resume las referencias. Para registrarlas o actualizarlas, use el módulo [Referencias](../referencias/index.md).
