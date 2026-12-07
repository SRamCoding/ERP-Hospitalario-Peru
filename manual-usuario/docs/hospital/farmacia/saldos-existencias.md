# Saldos y existencias (Saldos, Saldo Almacén y DIGEMID)

Tres opciones del menú muestran el stock actual de medicamentos por lote: **Saldos**, **Saldo Almacén** y **DIGEMID**. Comparten la misma pantalla y los mismos datos, y permiten descargar el resultado en **PDF** o **CSV**.

**Ruta de menú:** Portal Hospital › Farmacia › Saldos / Saldo Almacén / DIGEMID
**Permiso necesario:** módulo *Farmacia* habilitado en su perfil.

| Opción del menú | Título de la pantalla | Uso habitual |
|---|---|---|
| **Saldos** | **Saldos Farmacia** | Consultar el stock de una farmacia. |
| **Saldo Almacén** | **Saldo Almacén** | Consultar el stock de un almacén. |
| **DIGEMID** | **DIGEMID** | Obtener el listado de existencias con registro sanitario, lote y vencimiento para el control sanitario. |

Las tres muestran la misma información; la diferencia está en el almacén o farmacia que usted elija en el filtro.

## Vista general de la pantalla

- **Almacén / farmacia**: limita el resultado a un lugar. Si lo deja vacío, se listan todos.
- **Documento, receta o producto**: busca por nombre comercial, código del medicamento o número de lote.
- Los campos de fecha no se usan en estos reportes.
- Botones **Buscar**, **PDF** y **CSV**.

La tabla lista solo los lotes con stock mayor que cero, ordenados del que vence primero al que vence último:

| Columna | Contenido |
|---|---|
| **Código** | Código interno del medicamento. |
| **Medicamento** | Nombre comercial. |
| **Almacén** | Almacén o farmacia donde está el lote. |
| **Lote** | Número de lote. |
| **Vencimiento** | Fecha de vencimiento del lote. |
| **Cantidad** | Stock actual del lote. |
| **Valor** | Cantidad × costo unitario. |

## Consultar existencias

1. Seleccione el **Almacén / farmacia** (opcional).
2. Escriba un medicamento, código o lote (opcional).
3. Haga clic en **Buscar**.

## Descargar en PDF o CSV

Haga clic en **PDF** o **CSV**. El archivo se abre en una pestaña nueva. Además de las columnas de la tabla, el archivo incluye datos como DCI, unidad, forma farmacéutica, concentración, registro sanitario, si requiere receta, si es controlado, si requiere cadena de frío, costo y estado del lote.

El estado del lote en el archivo se calcula así:

| Estado | Significado |
|---|---|
| **VENCIDO** | La fecha de vencimiento ya pasó. |
| **VENCIMIENTO** | Vence dentro de los próximos 90 días. |
| Otro valor (por ejemplo, **LIBERADO**) | Lote vigente; se muestra el estado registrado del lote. |

!!! tip "Consejo"
    Revise periódicamente los lotes en estado **VENCIMIENTO** para priorizar su uso. Al dispensar recetas, el sistema ya entrega primero los lotes que vencen antes (FEFO).

## Validaciones y mensajes frecuentes

- "No hay registros con estos filtros." — No hay stock que coincida con el almacén o el texto buscado.
