# Movimientos

Un movimiento es la atención de laboratorio de una orden: se agenda en una fecha, se registra la toma de muestra, se ingresan los resultados y se valida el informe. Desde aquí también se imprimen el ticket y el informe de resultados.

**Ruta de menú:** Portal Hospital › Laboratorio › Movimientos
**Permiso necesario:** módulo *Laboratorio* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Laboratorio · Movimientos**. En la cabecera están **Actualizar**, **Exportar CSV** (descarga los movimientos filtrados) y **Agregar** (abre **Agendar / editar laboratorio**).

### Filtros de búsqueda

| Filtro | Descripción |
|---|---|
| **N.° movimiento** | Número del movimiento (empieza con ML). |
| **N.° historia clínica** | Historia clínica del paciente. |
| **N.° cuenta** | Número de cuenta. |
| **Apellido paterno** | Apellido paterno del paciente. |
| **Fecha** | Fecha programada del movimiento. |
| **Estado** | **Todos**, **agendado**, **en_proceso**, **atendido** o **anulado**. |
| **Tipo de servicio** | **Consulta externa**, **Apoyo al diagnóstico**, **Hospitalización**, **Emergencia**. |

Pulse **Buscar** o **Limpiar**.

### Tabla de resultados

Columnas: **Número**, **N.° cuenta**, **HC**, **Paciente**, **Estado**, **Fecha** (fecha programada), **Ordena prueba**, **Servicio**, **Fuente financ.**, **Registrado por**. El icono del ojo (Ver) abre el detalle del movimiento. Puede elegir 10, 20 o 50 filas en **Mostrar** y navegar con **Anterior** / **Siguiente**.

## Agendar una orden

Puede llegar a este formulario de tres formas: con **Agregar** en esta pantalla, con **Agendar laboratorio** desde el detalle de una orden, o automáticamente al guardar una orden nueva.

### 1. Buscar la orden (solo si entró con Agregar)

1. En **Registrar por**, elija cómo buscará: **N.° orden**, **N.° cuenta** o **Historia clínica**.
2. Escriba el valor en **Número** y pulse **Buscar**.
3. Haga clic en la orden de la lista (se muestra número de orden y paciente). Solo aparecen órdenes **pendientes**.

Si la orden aún no existe, pulse **Crear orden**: se abre el formulario de [registro de orden](ordenes-de-laboratorio.md#registrar-una-orden-nueva) y, al guardarla, vuelve aquí con la orden cargada.

### 2. Revisar los datos del paciente

Al elegir la orden aparece una tarjeta con el paciente (HC, sexo, nacimiento, teléfono), la cuenta, el número de orden, la especialidad, el tipo de servicio, el servicio, la fuente de financiamiento y el **Médico orden**. Más abajo se muestra la tabla **Exámenes históricos del paciente** (fecha, movimiento, examen, cuenta, comprobante y orden) si el paciente tiene exámenes anteriores.

### 3. Completar el agendamiento

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Fecha realiza** | Sí | Fecha en que se atenderá. Por defecto, hoy. Debe tener cupos configurados. |
| **Agendamiento por** | Sí | **Paciente (N.° cuenta - orden)** u **Orden**. |
| **Cuenta nueva** | Sí | **No** / **Sí**. Si elige **Sí** y la orden no tiene número de cuenta, el sistema le asigna uno. |
| **Médico orden** | Sí | Viene de la orden; puede cambiarlo. |
| **Toma examen** | Sí | Personal responsable de la toma de muestra. |
| **Comprobante** | No | Anotación libre del número de comprobante. |
| **Observaciones** | No | Notas del agendamiento. |

!!! note "Nota"
    Como indica la pantalla: "La cuenta nueva es una referencia de laboratorio; no genera un cobro en Caja."

### 4. Revisar los exámenes y precios

Los exámenes de la orden se cargan en una tabla con **Código**, **Descripción**, **Cantidad**, **Precio unitario S/**, **Subtotal S/** y **Acción**.

- Puede cambiar **Cantidad** (1 a 1000) y **Precio unitario S/** (el precio del catálogo se propone por defecto).
- Puede añadir exámenes adicionales con **Buscar exámenes** › **Buscar**, eligiendo en **Examen** y pulsando **Agregar**.
- Puede quitar con la **X** solo los exámenes que usted añadió; los que vienen de la orden no se pueden quitar.
- Debajo se muestra el **Total S/**.

Pulse **Guardar movimiento**. Aparece "Movimiento guardado." y se abre el detalle. El movimiento queda **agendado**, la orden pasa a **en_proceso** y se ocupa un cupo de la fecha.

## Ver el detalle de un movimiento

El detalle muestra el número del movimiento, el paciente y el estado; además HC, cuenta, servicio, médico y **Toma examen**.

### Estado de pago

Se muestra el **Total S/** y una etiqueta con el estado de pago, calculado a partir de los cobros registrados en Caja:

| Etiqueta | Significado |
|---|---|
| **Pagado** | Lo cobrado en Caja cubre el total. |
| **Pago parcial** | Se cobró una parte. |
| **Pendiente de pago** | No hay cobros registrados. |

Si no está pagado, se indica el monto pendiente y el enlace **cobrar en Caja**, que lleva a Caja › Cobro por Paciente.

### Botones del detalle

| Botón | Cuándo aparece | Qué hace |
|---|---|---|
| **Editar** | Estado **agendado** | Abre el formulario para cambiar fecha, responsable, exámenes, precios, etc. Se guarda con **Actualizar**. |
| **Ticket PDF** | Siempre | Descarga el ticket de laboratorio: datos del paciente, exámenes programados con precios y total. El ticket indica "Importe referencial - no es comprobante de pago". |
| **Auditoría** | Siempre | Muestra la tabla de cambios del movimiento (Fecha UTC, Acción, Usuario y **Ver cambios** con los valores antes y después). |
| **Registrar toma de muestra** | Estado **agendado** | Marca que la muestra fue tomada. El movimiento pasa a **en_proceso**. |
| **Resultados PDF** | Estado **atendido** | Descarga el informe de resultados validado. |
| **Cerrar** | Siempre | Oculta el detalle. |

## Registrar la toma de muestra

1. Abra el movimiento **agendado**.
2. Pulse **Registrar toma de muestra**.
3. Aparece "Operación registrada." y el estado cambia a **en_proceso**. Se guarda la hora de la toma.

A partir de este momento ya no se puede **Editar** el movimiento, pero sí ingresar resultados.

## Registrar resultados

Para cada examen del movimiento se muestra un bloque con el código y nombre, el tipo de muestra, la cantidad y el subtotal. Cada bloque tiene una o más filas de parámetros:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Parámetro** | Sí | Nombre del parámetro medido. Se propone el nombre del examen. |
| **Resultado** | Sí | Valor obtenido. |
| **Unidad** | No | Se propone la unidad del catálogo. |
| **Referencia** | No | Valores de referencia; se proponen los del catálogo. |
| **Observación** | No | Comentario sobre el parámetro. |

- Pulse **Agregar parámetro** para añadir otra fila al examen (por ejemplo, en un hemograma).
- Pulse la **X** para quitar una fila.
- Pulse **Guardar resultados** para guardar como borrador. Aparece "Resultados guardados como borrador." Puede volver a editarlos mientras el estado sea **en_proceso**.

Los campos de resultados solo se pueden escribir cuando el movimiento está **en_proceso**; en otros estados se ven bloqueados.

## Validar el informe

1. Verifique que cada examen tenga al menos un parámetro con **Parámetro** y **Resultado** completos.
2. Pulse **Guardar y validar informe**.
3. El sistema guarda los resultados y valida. Aparece "Informe validado. Los resultados quedan cerrados."
4. El movimiento pasa a **atendido** y la orden a **completada**. Se muestra "Validado por ... · fecha UTC".
5. Pulse **Resultados PDF** para descargar el informe. Incluye los datos del paciente (con su edad), un cuadro por examen con parámetro, resultado, unidad y referencia/observación, y el bloque **Validación del informe** con el responsable y la fecha.

!!! warning "Importante"
    Una vez validado, los resultados ya no se pueden modificar ni el movimiento se puede anular.

## Anular un movimiento

Disponible solo en estados **agendado** y **en_proceso**.

1. En el detalle, escriba el **Motivo de anulación** (obligatorio).
2. Pulse **Anular movimiento**.
3. El movimiento pasa a **anulado**, la orden a **anulada** y el cupo de esa fecha se libera. El motivo queda visible como "Motivo: ...".

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **agendado** | Programado para una fecha; la muestra aún no se toma. | **Editar**, **Registrar toma de muestra**, **Anular movimiento**, **Ticket PDF**, **Auditoría**. |
| **en_proceso** | Muestra tomada; se ingresan resultados. | **Guardar resultados**, **Guardar y validar informe**, **Anular movimiento**, **Ticket PDF**, **Auditoría**. |
| **atendido** | Informe validado y cerrado. | **Resultados PDF**, **Ticket PDF**, **Auditoría**. |
| **anulado** | Atención cancelada. | **Ticket PDF**, **Auditoría** (solo consulta). |

## Validaciones y mensajes frecuentes

- "Configure los cupos de laboratorio para esta fecha" — No hay cupos registrados para la **Fecha realiza**. Regístrelos en [Cupos](cupos.md) o elija otra fecha.
- "No quedan cupos disponibles para esta fecha" — Se agotaron los cupos del día. Elija otra fecha o amplíe los cupos.
- "No se encontraron órdenes pendientes." — No hay órdenes pendientes con ese número; verifique o use **Crear orden**.
- "La orden ya fue procesada o anulada" / "Esta orden ya tiene un movimiento" — La orden ya fue agendada; búsquela en la tabla de movimientos.
- "Debe incluir todos los exámenes solicitados en la orden" — No se pueden quitar exámenes de la orden al agendar.
- "No repita exámenes" — Hay un examen duplicado en la tabla.
- "Solo se puede editar un movimiento agendado sin cambios concurrentes" — El movimiento ya no está agendado o alguien lo modificó; pulse **Actualizar** y vuelva a abrirlo.
- "El movimiento cambió. Actualice la pantalla" — Otro usuario modificó el movimiento mientras usted lo tenía abierto.
- "La muestra ya fue tomada o el movimiento está cerrado" — La toma ya se registró antes.
- "Complete al menos un resultado por examen." — Algún examen no tiene parámetro o resultado.
- "Solo se pueden editar resultados en proceso; actualice si hubo cambios" — El movimiento no está **en_proceso** o fue modificado por otro usuario.
- "Debe registrar la toma de muestra antes de validar" — Primero pulse **Registrar toma de muestra**.
- "Registre resultados de todos los exámenes antes de validar" — Falta guardar resultados de algún examen.
- "No se puede anular un movimiento cerrado" — Los movimientos **atendido** o **anulado** no se anulan.
- "Indique el motivo de anulación" — Escriba el motivo antes de anular.
- "El informe se emite después de validar todos los resultados" — El PDF de resultados solo está disponible cuando el movimiento está **atendido**.

## Consejos

!!! tip "Consejo"
    Use **Guardar resultados** a medida que avance el procesamiento y deje **Guardar y validar informe** para cuando el profesional responsable haya revisado todo.
