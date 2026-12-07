# Farmacia

El módulo **Farmacia** controla los medicamentos del hospital: la atención de las recetas que emiten los médicos, la entrada y salida de productos en almacenes y farmacias, la venta al paciente, las preparaciones de farmacotecnia y los reportes de existencias y movimientos.

**Ruta de menú:** Portal Hospital › Farmacia
**Permiso necesario:** módulo *Farmacia* habilitado en su perfil.

Todas las pantallas del módulo muestran debajo del título el texto **Farmacia hospitalaria · SISMED / DIGEMID**.

## Quién lo usa

- **Químicos farmacéuticos y técnicos de farmacia**: dispensan recetas, registran ventas y preparaciones.
- **Personal de almacén**: registra ingresos de compras o donaciones y distribuye stock a las farmacias.
- **Jefatura de farmacia**: consulta saldos, kardex y reportes para el control de inventario.

## Submódulos

| Opción del menú | Para qué sirve | Página del manual |
|---|---|---|
| **Recetas** | Ver las recetas de consulta externa, dispensarlas e imprimirlas en PDF. | [Recetas](recetas.md) |
| **Ingreso Almacén** | Registrar notas de ingreso de medicamentos a un almacén. | [Ingresos y salidas de almacén y farmacia](movimientos-almacen-farmacia.md) |
| **Salida Almacén** | Registrar notas de salida desde un almacén (distribución, transferencia, merma, etc.). | [Ingresos y salidas de almacén y farmacia](movimientos-almacen-farmacia.md) |
| **Ingreso Farmacia** | Registrar notas de ingreso a una farmacia. | [Ingresos y salidas de almacén y farmacia](movimientos-almacen-farmacia.md) |
| **Salida Farmacia** | Registrar notas de salida desde una farmacia. | [Ingresos y salidas de almacén y farmacia](movimientos-almacen-farmacia.md) |
| **Venta Farmacia** | Registrar la venta de medicamentos a un paciente para su cobro en Caja. | [Venta Farmacia](venta-farmacia.md) |
| **Farmacotecnia** | Registrar órdenes de redosificación o fórmulas magistrales. | [Farmacotecnia](farmacotecnia.md) |
| **Medicamentos**, **ICI Diario**, **IDI Diario**, **Kardex - PDF** | Reportes de movimientos de un periodo. | [Medicamentos, ICI Diario, IDI Diario y Kardex - PDF](medicamentos-ici-idi-kardex.md) |
| **Saldos**, **Saldo Almacén**, **DIGEMID** | Reportes de existencias por lote y vencimiento. | [Saldos y existencias](saldos-existencias.md) |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Ingreso Almacén<br/>compra o donación] --> B[Salida Almacén<br/>distribución a farmacia]
    B --> C[Stock en farmacia]
    D[Médico emite receta<br/>en Consulta Externa] --> E[Recetas<br/>Dispensar por FEFO]
    C --> E
    C --> F[Venta Farmacia<br/>con N.º de cuenta]
    F --> G[Caja<br/>Cobro por Paciente]
```

1. El almacén registra la llegada de medicamentos con una nota en **Ingreso Almacén** (lote, vencimiento, cantidad y precio).
2. El almacén envía stock a una farmacia con una nota en **Salida Almacén** indicando el destino. El stock pasa automáticamente al destino.
3. El médico registra la receta durante la atención en Consulta Externa. La receta aparece en **Recetas**.
4. La farmacia dispensa la receta con **Dispensar por FEFO**: el sistema descuenta primero los lotes que vencen antes.
5. Si el paciente compra medicamentos, la farmacia registra la venta en **Venta Farmacia** con el número de cuenta del paciente.
6. El cajero cobra la venta en Caja › **Cobro por Paciente**. El detalle de la venta muestra luego si está **Pagado**, con **Pago parcial** o **Pendiente de pago**. Vea el módulo [Caja](../caja/index.md).
7. La jefatura revisa existencias y movimientos en los reportes y los descarga en **PDF** o **CSV**.

!!! note "Nota"
    Los almacenes, farmacias y el catálogo de medicamentos se configuran fuera de este módulo. Desde el Portal Hospital puede consultar el catálogo en [Catálogo de Bienes e Insumos](../fact-config/catalogo-bienes-insumos.md).
