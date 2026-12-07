# Comprobantes de Pago

Lista todos los cobros registrados en Caja. Permite buscarlos, ver su detalle, volver a descargar el comprobante en PDF, anular un cobro y exportar la lista a CSV. Los cobros nuevos se registran en [Cobro por Paciente](cobro-por-paciente.md).

**Ruta de menú:** Portal Hospital › Caja › Comprobantes de Pago
**Permiso necesario:** módulo *Caja* habilitado en su perfil.

## Vista general de la pantalla

En la cabecera está el botón **Exportar CSV**.

**Filtros:**

| Filtro | Descripción |
|---|---|
| **N.° comprobante** | Número completo o parte de él. |
| **N.° cuenta** | Número de cuenta completo o parte de él. |
| **Fecha** | Día de registro del cobro. |
| **Estado** | **Todos**, **Registrado** o **Anulado**. |
| **Forma de pago** | **Todas**, **Efectivo**, **Tarjeta**, **Transferencia** o **Seguro**. |

Y el botón **Buscar**.

**Tabla** (título **Comprobantes · *n* registros**, los más recientes primero, 20 por página):

| Columna | Contenido |
|---|---|
| **N.°** | Número del comprobante. |
| **Fecha** | Fecha y hora de registro. |
| **Cuenta** | Número de cuenta cobrada. |
| **Paciente** | Nombre del paciente. |
| **Forma pago** | Forma de pago usada. |
| **Monto S/** | Total cobrado. |
| **Estado** | **registrado** o **anulado**. |
| **Acciones** | Icono del ojo (Ver detalle) e icono de descarga (Comprobante PDF). |

Use **Anterior** y **Siguiente** para cambiar de página.

## Buscar un comprobante

1. Complete uno o más filtros.
2. Haga clic en **Buscar**.

## Ver el detalle de un cobro

1. Haga clic en el icono del ojo de la fila.
2. Debajo de la tabla aparece el detalle: número, estado, cuenta, paciente, **Caja** y **Sesión** (turno), la tabla de conceptos (**Origen**, **Descripción**, **Monto S/**) y el **Total S/**.
3. Para ocultarlo, haga clic en **Cerrar**.

## Volver a descargar el comprobante

Haga clic en el icono de descarga de la fila. Se descarga el PDF del comprobante interno, igual al que se obtiene al cobrar.

## Anular un cobro

1. Abra el detalle del cobro con el icono del ojo.
2. En **Motivo de anulación**, escriba por qué se anula.
3. Haga clic en **Anular cobro**.

Aparece el mensaje "Cobro anulado." El cobro pasa a estado **anulado** y su monto vuelve a quedar pendiente en la cuenta del paciente. El motivo queda visible en el detalle como "Motivo: …".

!!! warning "Importante"
    Solo se puede anular un cobro mientras el turno de caja en que se registró siga abierto. Una vez cerrado el turno en [Mi Caja](mi-caja.md), la anulación ya no es posible.

## Exportar a CSV

1. Ajuste los filtros (los mismos de la búsqueda).
2. Haga clic en **Exportar CSV**.

Se descarga un archivo con número, fecha, cuenta, paciente, DNI, forma de pago, fuente de financiamiento, monto, estado y usuario que registró cada cobro. El archivo admite hasta 10 000 registros.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **registrado** | Cobro vigente. Cuenta como pagado en la cuenta del paciente. | Ver, descargar PDF, anular (si el turno sigue abierto). |
| **anulado** | Cobro anulado con motivo. No cuenta como pagado. | Ver y descargar PDF. |

## Validaciones y mensajes frecuentes

- "Sin comprobantes." — Ningún cobro coincide con los filtros.
- "Este cobro ya está anulado" — El cobro se anuló antes.
- "No se puede anular un cobro de una sesión de caja ya cerrada" — El turno ya se cerró.
- "Acote los filtros: el reporte admite hasta 10000 registros" — Use una fecha u otro filtro para reducir el resultado antes de exportar.
