# Ingresos y salidas de almacén y farmacia

Esta página explica cuatro opciones del menú que comparten la misma pantalla: **Ingreso Almacén**, **Salida Almacén**, **Ingreso Farmacia** y **Salida Farmacia**. En ellas se registran las notas de entrada y salida de medicamentos, lote por lote, para mantener el stock al día.

**Ruta de menú:** Portal Hospital › Farmacia › Ingreso Almacén / Salida Almacén / Ingreso Farmacia / Salida Farmacia
**Permiso necesario:** módulo *Farmacia* habilitado en su perfil.

| Opción del menú | Título de la pantalla | Uso |
|---|---|---|
| **Ingreso Almacén** | **Nota de Ingreso Almacén** | Entrada de medicamentos a un almacén. |
| **Salida Almacén** | **Nota de Salida Almacén** | Salida de medicamentos desde un almacén. |
| **Ingreso Farmacia** | **Nota de Ingreso Farmacia** | Entrada de medicamentos a una farmacia. |
| **Salida Farmacia** | **Nota de Salida Farmacia** | Salida de medicamentos desde una farmacia. |

## Vista general de la pantalla

**Filtros** (parte superior):

- **Almacén / farmacia**: muestra solo los movimientos donde ese almacén o farmacia es origen o destino.
- Dos fechas (desde y hasta). Al abrir la pantalla ambas tienen la fecha de hoy.
- **Documento, receta o producto**: busca por número de movimiento, número de documento o número de cuenta del paciente.
- Botón **Buscar**.
- Botón **Nueva nota**: abre el formulario de registro.

**Tabla de movimientos** (los más recientes primero):

| Columna | Contenido |
|---|---|
| **Movimiento** | Número generado por el sistema. |
| **Fecha** | Fecha y hora de registro. |
| **Concepto** | Motivo del movimiento (por ejemplo, **COMPRA** o **DISTRIBUCIÓN**). |
| **Estado** | Estado del movimiento. Las notas registradas desde esta pantalla quedan en **CONFIRMADO**. |
| **Total** | Suma de cantidad × precio de todas las líneas. |
| **Acciones** | Botón **Detalle**. |

!!! note "Nota"
    La tabla muestra como máximo los 20 movimientos más recientes que cumplen los filtros. Use las fechas o el texto de búsqueda para encontrar movimientos más antiguos.

En **Salida Farmacia** también aparecen las dispensaciones de recetas (concepto **DISPENSACION**) y las ventas (concepto **VENTA**), porque ambas descuentan stock de una farmacia.

## Registrar una nota de ingreso

Válido para **Ingreso Almacén** e **Ingreso Farmacia**.

1. Haga clic en **Nueva nota**. Aparece el formulario **Nueva Nota de Ingreso…**
2. Complete los datos de cabecera (vea la tabla).
3. Agregue cada medicamento en la fila de detalle:
    1. Seleccione el **Medicamento**.
    2. Escriba el número de **Lote**.
    3. Indique la fecha de vencimiento. No se aceptan fechas pasadas.
    4. Escriba la **Cantidad** y el **Precio** unitario.
    5. Haga clic en **Añadir**. La línea aparece en la tabla inferior (**Medicamento**, **Lote**, **Vencimiento**, **Cantidad**, **Precio**).
4. Repita el paso 3 para cada medicamento.
5. Haga clic en **Confirmar movimiento**. El stock del destino aumenta de inmediato.

Para salir sin guardar, haga clic en **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Almacén / farmacia de destino** | Sí | Dónde ingresan los medicamentos. |
| **Concepto del movimiento** | Sí | **COMPRA**, **TRANSFERENCIA**, **DEVOLUCIÓN**, **DONACIÓN** o **AJUSTE DE INVENTARIO**. |
| **N.º documento** | No | Número del documento de la nota. |
| **Documento origen** | No | Documento que respalda el ingreso (guía, factura, etc.). |
| **N.º cuenta paciente** | No | Número de cuenta, si el movimiento corresponde a un paciente. |
| **SIS / particular / estrategia** | No | Fuente de financiamiento. Al escribir, el sistema sugiere los seguros configurados en el hospital. |
| **Observaciones** | No | Texto libre. |

!!! info "Lotes nuevos"
    Si el lote no existía en ese almacén o farmacia, el sistema lo crea con el precio indicado. Ese precio se usa también como precio de venta del lote al dispensar recetas.

## Registrar una nota de salida

Válido para **Salida Almacén** y **Salida Farmacia**.

1. Haga clic en **Nueva nota**.
2. Seleccione **Almacén / farmacia de origen \***. El sistema carga los lotes con stock de ese lugar.
3. Si es una distribución o transferencia, seleccione el destino en **Destino (solo transferencia)**. La lista no incluye el mismo origen.
4. Seleccione el **Concepto del movimiento**: **DISTRIBUCIÓN**, **TRANSFERENCIA**, **DISPENSACIÓN**, **DEVOLUCIÓN**, **MERMA** o **AJUSTE DE INVENTARIO**.
5. Complete los demás campos de cabecera si los necesita (los mismos de la nota de ingreso).
6. Agregue cada medicamento:
    1. En **Medicamento y lote disponible \*** elija el lote. Cada opción muestra código, nombre, lote y stock. El precio se completa con el costo del lote.
    2. Revise el stock en **Disponible**.
    3. Escriba la **Cantidad**. Puede ajustar el **Precio**.
    4. Haga clic en **Añadir**.
7. Haga clic en **Confirmar movimiento**.

El stock del origen disminuye de inmediato. Si eligió un destino, el mismo lote se suma al stock del destino en la misma operación.

!!! warning "Importante"
    Deje vacío **Destino (solo transferencia)** cuando la salida no va a otro almacén o farmacia (por ejemplo, una **MERMA**). Si elige un destino, el stock se trasladará a ese lugar.

## Ver el detalle de un movimiento

1. Haga clic en **Detalle** en la fila del movimiento.
2. La ventana **Detalle** muestra el número, el concepto y el estado, y una tabla con **Medicamento**, **Lote**, **Vence**, **Cantidad** y **Precio**.

## Validaciones y mensajes frecuentes

Mensajes que aparecen en el formulario:

- "Selecciona un medicamento." — No eligió el medicamento antes de **Añadir** (ingresos).
- "Selecciona un lote con stock disponible." — No eligió un lote antes de **Añadir** (salidas).
- "Ingresa el número de lote." / "Ingresa la fecha de vencimiento." — Faltan datos del lote.
- "El lote está vencido; no puede incorporarse al stock disponible." — La fecha de vencimiento es anterior a hoy. Los lotes vencidos no se pueden ingresar ni mover.
- "La cantidad debe ser mayor que cero."
- "La cantidad supera el stock disponible (*n*)." — Reduzca la cantidad al stock mostrado.
- "Selecciona el concepto del movimiento."
- "Selecciona el almacén o farmacia de destino." / "Selecciona el almacén o farmacia de origen."
- "Añade por lo menos un medicamento a la nota."
- "Stock insuficiente para *medicamento*, lote *n*" — Otro usuario consumió el stock mientras usted llenaba la nota. Vuelva a elegir el lote.

El botón **Confirmar movimiento** permanece desactivado hasta que haya elegido el concepto, el almacén correspondiente y al menos un medicamento.

## Consejos

!!! tip "Consejo"
    Para abastecer una farmacia desde el almacén use **Salida Almacén** con concepto **DISTRIBUCIÓN** y la farmacia como destino. No necesita registrar además un **Ingreso Farmacia**: el stock llega al destino automáticamente.
