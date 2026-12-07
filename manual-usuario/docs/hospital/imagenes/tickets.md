# Tickets

Pantalla para ubicar rápidamente un estudio agendado y descargar el ticket que se entrega al paciente.

**Ruta de menú:** Portal Hospital › Imagenes › Tickets
**Permiso necesario:** módulo *Imagenes* habilitado en su perfil.

## Vista general de la pantalla

Muestra la misma lista de estudios que [Atenciones](atenciones.md), sin la bandeja de órdenes ni los indicadores, y sin botón **Agregar**. En la cabecera están **Actualizar** y **Exportar CSV**.

- Botones de estado: **Todos**, **Agendado**, **En proceso**, **Atendido**, **Anulado**.
- **Más filtros**: **N.° movimiento**, **N.° historia clínica**, **N.° cuenta**, **Apellido paterno**, **Fecha**, **Estado** y **Tipo de servicio**. Pulse **Buscar** o **Limpiar**.
- Tabla **Tickets · N registros** con las columnas **Número**, **N.° cuenta**, **HC**, **Paciente**, **Estado**, **Fecha**, **Ordena estudio**, **Servicio**, **Fuente financ.** y **Registrado por**.

En **Acciones** de cada fila hay:

- Icono del ojo (Ver): abre el detalle del estudio.
- Icono del ticket: descarga el ticket en PDF directamente.

## Descargar un ticket

1. Busque al paciente (por ejemplo, con **Apellido paterno** o **N.° historia clínica** en **Más filtros**).
2. En la fila del estudio, pulse el icono del ticket.
3. Se descarga el PDF. Imprímalo y entréguelo al paciente.

El contenido del ticket se describe en [Atenciones › Documentos que se imprimen](atenciones.md#documentos-que-se-imprimen).

## Otras acciones

Al abrir el detalle (icono del ojo o clic en la fila) tiene las mismas opciones que en [Atenciones](atenciones.md#detalle-del-estudio): **Editar**, **Ticket PDF**, **Auditoría**, **Registrar toma del estudio**, redacción y validación del informe, **Informe PDF** y anulación, según el estado.

!!! note "Nota"
    El ticket muestra un importe referencial; no es comprobante de pago.
