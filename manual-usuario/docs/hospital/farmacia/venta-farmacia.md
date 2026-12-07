# Venta Farmacia

Registra la venta de medicamentos a un paciente. La venta descuenta el stock de la farmacia y queda como cargo pendiente en la cuenta del paciente, para que se cobre en Caja.

**Ruta de menú:** Portal Hospital › Farmacia › Venta Farmacia
**Permiso necesario:** módulo *Farmacia* habilitado en su perfil. Para cobrar la venta se necesita el módulo *Caja*.

## Vista general de la pantalla

La pantalla funciona igual que las notas de salida (vea [Ingresos y salidas de almacén y farmacia](movimientos-almacen-farmacia.md)), pero solo muestra movimientos con concepto **VENTA**.

- Filtros: **Almacén / farmacia**, fechas desde y hasta (por defecto, hoy), **Documento, receta o producto** (número de movimiento, de documento o de cuenta) y **Buscar**.
- Botón **Nueva venta**.
- Tabla con las columnas **Movimiento**, **Fecha**, **Concepto**, **Estado**, **Total** y **Acciones** (**Detalle**).

## Registrar una venta

1. Haga clic en **Nueva venta**. Aparece el formulario **Nueva Venta Farmacia**.
2. En **Almacén / farmacia de origen \***, seleccione la farmacia que vende.
3. En **Concepto del movimiento**, seleccione **VENTA** (es la única opción).
4. Escriba el **N.º cuenta paciente**. Es el número de cuenta que se usará en Caja para cobrar.
5. Si corresponde, indique la fuente de financiamiento en **SIS / particular / estrategia** y el **N.º documento**.
6. Agregue cada medicamento:
    1. Elija el lote en **Medicamento y lote disponible \***.
    2. Revise el stock en **Disponible**.
    3. Escriba la **Cantidad** y revise el **Precio** (se propone el costo del lote; puede modificarlo).
    4. Haga clic en **Añadir**.
7. Haga clic en **Confirmar movimiento**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Almacén / farmacia de origen** | Sí | Farmacia de donde sale el producto. |
| **Concepto del movimiento** | Sí | Siempre **VENTA**. |
| **N.º cuenta paciente** | No para el sistema, sí en la práctica | Sin este número la venta no aparecerá en la cuenta del paciente en Caja. |
| **SIS / particular / estrategia** | No | Fuente de financiamiento. |
| **N.º documento**, **Documento origen**, **Observaciones** | No | Datos de referencia. |
| **Destino (solo transferencia)** | No | Déjelo vacío en una venta. |

!!! warning "Importante"
    Registre siempre el **N.º cuenta paciente**. Caja solo puede cobrar las ventas de farmacia que tienen el número de cuenta del paciente.

## Ver el estado de pago de una venta

1. Haga clic en **Detalle** en la fila de la venta.
2. Debajo del número, concepto y estado, verá el **Total S/** y el estado de pago:

| Estado de pago | Significado |
|---|---|
| **Pagado** | Caja cobró el total de la venta. |
| **Pago parcial** | Caja cobró solo una parte. Se indica el monto pendiente y el texto "cobrar en Caja". |
| **Pendiente de pago** | Aún no se ha cobrado nada. |

El estado de pago lo calcula el sistema a partir de los cobros registrados en Caja. La farmacia no marca la venta como pagada.

## Flujo con Caja

```mermaid
flowchart LR
    A[Venta Farmacia<br/>con N.º cuenta] --> B[Caja › Cuentas<br/>cargo FARMACIA pendiente]
    B --> C[Caja › Cobro por Paciente]
    C --> D[Detalle de la venta:<br/>Pagado]
```

En Caja, la venta aparece como un cargo de origen **FARMACIA** con la descripción "Farmacia · Venta *número*". Vea [Cobro por Paciente](../caja/cobro-por-paciente.md).

## Validaciones y mensajes frecuentes

Son los mismos de las notas de salida (vea [Ingresos y salidas de almacén y farmacia](movimientos-almacen-farmacia.md#validaciones-y-mensajes-frecuentes)), por ejemplo "La cantidad supera el stock disponible (*n*)." o "Añade por lo menos un medicamento a la nota."
