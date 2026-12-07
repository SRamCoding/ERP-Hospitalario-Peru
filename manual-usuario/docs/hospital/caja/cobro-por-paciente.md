# Cobro por Paciente

Permite cobrar los cargos pendientes de la cuenta de un paciente, total o parcialmente, y descargar el comprobante en PDF.

**Ruta de menú:** Portal Hospital › Caja › Cobro por Paciente
**Permiso necesario:** módulo *Caja* habilitado en su perfil y un turno abierto en [Mi Caja](mi-caja.md).

## Vista general de la pantalla

Al entrar, el sistema verifica su turno ("Verificando turno..."):

- Si no tiene turno abierto, verá "No tiene un turno de caja abierto." y el botón **Abrir turno en Mi Caja**.
- Si tiene turno abierto, verá el buscador **Buscar por N.° de cuenta, DNI o apellido** con el botón **Buscar**.

Al elegir una cuenta se muestra:

- Una tarjeta con el nombre del paciente, su **HC** y el número de **Cuenta**.
- La tabla de cargos con saldo pendiente: casilla de selección, **Origen**, **Descripción**, **Pendiente S/** y **A cobrar S/**.
- Los campos **Forma de pago** y **Fuente de financiamiento**.
- El **Total a cobrar S/** y el botón **Registrar cobro**.

Si llega desde el botón **Cobrar esta cuenta** de la pantalla [Cuentas](cuentas.md), la cuenta se carga automáticamente.

## Registrar un cobro

1. Escriba el número de cuenta, DNI o apellido del paciente (mínimo 2 caracteres) y haga clic en **Buscar**.
2. Haga clic en la cuenta correcta en la lista de resultados.
3. Revise los cargos. Todos los cargos con saldo vienen marcados y con el monto pendiente completo en **A cobrar S/**.
4. Desmarque los cargos que el paciente no pagará ahora.
5. Para un pago parcial, cambie el monto en **A cobrar S/**. No puede ser mayor que el pendiente.
6. Seleccione la **Forma de pago**.
7. Si corresponde, escriba la **Fuente de financiamiento**. Al escribir, el sistema sugiere los seguros configurados.
8. Revise el **Total a cobrar S/** y haga clic en **Registrar cobro**.

Aparece el mensaje "Cobro registrado.", la cuenta se actualiza con los nuevos saldos y se muestra el recuadro **Cobro registrado** con el número de comprobante y el monto.

| Campo | Obligatorio | Descripción |
|---|---|---|
| Casilla de cada cargo | Al menos una | Indica qué cargos se cobran. |
| **A cobrar S/** | Sí, para cada cargo marcado | Mayor que 0 y no mayor que el pendiente. |
| **Forma de pago** | Sí | **Efectivo** (valor inicial), **Tarjeta**, **Transferencia** o **Seguro**. |
| **Fuente de financiamiento** | No | Texto libre, hasta 100 caracteres. |

El botón **Registrar cobro** está desactivado mientras el total a cobrar sea 0.

## Descargar el comprobante

En el recuadro **Cobro registrado**, haga clic en **Comprobante PDF**. Se descarga el archivo con el título "Comprobante interno *número*" que contiene:

- **Datos del cobro**: paciente, historia clínica, número de cuenta, caja, sesión (turno), forma de pago, fuente de financiamiento, estado, quién lo registró y fecha (UTC).
- **Conceptos cobrados**: origen, descripción y monto de cada cargo.
- **Total**.

Puede volver a descargarlo después desde [Comprobantes de Pago](comprobantes-pago.md).

!!! note "Nota"
    El comprobante es un documento interno del hospital.

## Validaciones y mensajes frecuentes

- "No tiene un turno de caja abierto." — Abra su turno en [Mi Caja](mi-caja.md).
- "No se encontraron cuentas." — Revise el número, DNI o apellido.
- "Esta cuenta no tiene saldo pendiente." — Todos los cargos ya están pagados.
- "El monto de '*cargo*' excede lo pendiente (S/ *monto*)" — Otro cobro se registró antes o el monto es mayor que el saldo. Vuelva a cargar la cuenta y corrija el monto.
- "La sesión de caja no está abierta" — Su turno se cerró. Abra uno nuevo en **Mi Caja**.
- "No repita el mismo cargo en el cobro" — El mismo cargo aparece dos veces. Vuelva a cargar la cuenta.
