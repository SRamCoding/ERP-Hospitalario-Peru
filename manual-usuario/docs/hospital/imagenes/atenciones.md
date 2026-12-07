# Atenciones

Pantalla principal del servicio de imágenes. Reúne la bandeja de órdenes por atender, los indicadores del día a día y la lista de estudios agendados. Desde aquí se agenda, se registra la toma del estudio, se redacta y valida el informe, y se imprimen ticket e informe.

**Ruta de menú:** Portal Hospital › Imagenes › Atenciones
**Permiso necesario:** módulo *Imagenes* habilitado en su perfil.

## Vista general de la pantalla

### Cabecera

- **Actualizar**: recarga la lista.
- **Exportar CSV**: descarga los estudios que cumplen los filtros aplicados.
- **Agregar**: abre el panel **Agendar / editar estudio** para buscar o crear una orden.

### Indicadores

Una fila de tarjetas con contadores. Al hacer clic en ellas:

| Tarjeta | Qué cuenta | Al hacer clic |
|---|---|---|
| **Órdenes por atender** | Órdenes pendientes, sin agendar. | Lleva a la bandeja. |
| **Agendados** | Estudios en estado **Agendado**. | Filtra la tabla por ese estado. |
| **En proceso** | Estudios con la toma registrada. | Filtra la tabla. |
| **Informados** | Estudios con informe validado (**Atendido**). | Filtra la tabla. |

### Bandeja «Órdenes por atender»

Muestra las órdenes que llegaron de Consulta Externa, Emergencia, Hospitalización u otros servicios y aún no se agendan. Como indica la pantalla: "Solicitudes de estudio aún sin agendar. Al agendar se crea el movimiento de imagenología."

Cada tarjeta muestra:

- Paciente, DNI y HC.
- El origen (**Consulta externa**, **Apoyo al diagnóstico**, **Hospitalización** o **Emergencia**).
- Los estudios solicitados con su modalidad.
- La indicación clínica, si existe.
- El médico, la fecha y hora de la orden y su número.
- El botón **Agendar**.

Se muestran las primeras 12; pulse **Ver más órdenes** para cargar más. Si no hay ninguna aparece "No hay órdenes pendientes." El botón **Actualizar** de la bandeja la recarga.

### Barra de estados y filtros

- Botones rápidos: **Todos**, **Agendado**, **En proceso**, **Atendido**, **Anulado**.
- **Más filtros** / **Ocultar filtros** muestra u oculta el panel de búsqueda. Un número junto al botón indica cuántos filtros hay activos.

| Filtro | Descripción |
|---|---|
| **N.° movimiento** | Número del estudio (empieza con MI). |
| **N.° historia clínica** | Historia clínica. |
| **N.° cuenta** | Número de cuenta. |
| **Apellido paterno** | Apellido del paciente. |
| **Fecha** | Fecha programada. |
| **Estado** | **Todos**, **Agendado**, **En proceso**, **Atendido**, **Anulado**. |
| **Tipo de servicio** | **Consulta externa**, **Apoyo al diagnóstico**, **Hospitalización**, **Emergencia**. |

Pulse **Buscar** o **Limpiar**.

### Tabla de estudios

Título **Atenciones · N registros**. Columnas: **Número**, **N.° cuenta**, **HC**, **Paciente**, **Estado** (con etiqueta de color), **Fecha**, **Ordena estudio**, **Servicio**, **Fuente financ.**, **Registrado por**. Haga clic en cualquier fila o en el icono del ojo para abrir el detalle. Elija 10, 20 o 50 filas en **Mostrar** y navegue con **Anterior** / **Siguiente**.

El agendamiento y el detalle se abren en un panel lateral. Puede cerrarlo con **Cerrar**, haciendo clic fuera del panel o con la tecla **Esc**.

## Agendar una orden desde la bandeja

1. En la tarjeta de la orden, pulse **Agendar**.
2. Se abre **Agendar / editar estudio** con la orden ya cargada. Si su usuario está vinculado a un empleado, se propone usted como **Técnico responsable**.
3. Revise la tarjeta del paciente (HC, sexo, nacimiento, teléfono, cuenta, orden, especialidad, tipo de servicio, servicio, financiamiento y médico).
4. Complete los datos:

    | Campo | Obligatorio | Descripción |
    |---|---|---|
    | **Fecha realiza** | Sí | Fecha del estudio. Por defecto, hoy. |
    | **Agendamiento por** | Sí | **Paciente (N.° cuenta - orden)** u **Orden**. |
    | **Cuenta nueva** | Sí | **No** / **Sí**. Con **Sí**, si la orden no tiene cuenta, el sistema le asigna una. |
    | **Médico orden** | Sí | Viene de la orden; puede cambiarse. |
    | **Técnico responsable** | Sí | Tecnólogo que realizará el estudio. |
    | **Comprobante** | No | Anotación libre del comprobante. |
    | **Observaciones** | No | Notas; se imprimen en el ticket. |

    !!! note "Nota"
        "La cuenta nueva es una referencia de imagenología; no genera un cobro en Caja."

5. Revise la tabla de estudios (**Código**, **Descripción**, **Cantidad**, **Precio unitario S/**, **Subtotal S/**). Puede cambiar cantidad y precio, y añadir estudios con **Buscar estudios** › **Buscar** › **Estudio** › **Agregar**. Solo puede quitar (con la **X**) los estudios que usted añadió, no los de la orden. Se muestra el **Total S/**.
6. Si el paciente tiene estudios anteriores, se muestran en **Estudios históricos del paciente**.
7. Pulse **Guardar movimiento**. Aparece "Movimiento guardado." y se abre el detalle del estudio en estado **Agendado**.

## Agendar buscando la orden o creando una nueva

1. Pulse **Agregar** en la cabecera.
2. En **Registrar por** elija **N.° orden**, **N.° cuenta** o **Historia clínica**; escriba el valor en **Número** y pulse **Buscar**. Elija la orden de la lista (solo aparecen órdenes pendientes).
3. Si no existe la orden, pulse **Crear orden**:
    1. En **Buscar paciente por DNI, HC o apellidos** escriba y pulse **Buscar paciente**; elija al paciente.
    2. Complete los datos de la orden:

        | Campo | Obligatorio | Descripción |
        |---|---|---|
        | **Tipo de servicio** | Sí | **Consulta externa**, **Apoyo al diagnóstico** (por defecto), **Hospitalización** o **Emergencia**. |
        | **N.° cuenta** | No | Máximo 50 caracteres. |
        | **Fuente financiamiento** | Sí | Escriba o elija de la lista de seguros. |
        | **Servicio** | Sí | Servicio solicitante. |
        | **Especialidad** | No | Puede dejar **Sin especialidad**. |
        | **Médico orden** | Sí | Médico que solicita. |
        | **Indicación clínica** | No | Motivo del estudio; aparece en el informe. |

    3. Agregue los estudios con **Buscar estudios**, **Estudio** y **Agregar**.
    4. Pulse **Guardar orden**. Aparece "Orden registrada." y el formulario de agendamiento se carga con la nueva orden.
4. Continúe desde el paso 4 de la sección anterior.

## Detalle del estudio

El panel muestra el paciente, el número del estudio, la orden y la fecha. Debajo aparece una barra de avance con tres pasos: **Agendado** › **Toma del estudio** › **Informe validado**. Si el estudio fue anulado, en su lugar aparece "Movimiento anulado: motivo".

Datos mostrados: **DNI / HC**, **Médico solicitante**, **Servicio**, **Técnico responsable**, **Cuenta**, **Financiamiento** e **Indicación clínica**.

| Botón | Cuándo aparece | Qué hace |
|---|---|---|
| **Editar** | **Agendado** | Reabre el formulario para modificar fecha, técnico, estudios, precios, etc. Se guarda con **Actualizar**. |
| **Ticket PDF** | Siempre | Descarga el ticket del paciente. |
| **Auditoría** | Siempre | Muestra el historial de cambios (Fecha UTC, Acción, Usuario, **Ver cambios**). |
| **Registrar toma del estudio** | **Agendado** | Marca que el estudio se realizó. Pasa a **En proceso**. |
| **Informe PDF** | **Atendido** | Descarga el informe validado. |

## Registrar la toma del estudio

1. Abra el estudio **Agendado**.
2. Pulse **Registrar toma del estudio**.
3. Aparece "Operación registrada." y el estado pasa a **En proceso**. Se guarda la hora de la toma.

## Redactar y validar el informe

Para cada estudio del movimiento se muestra un bloque con su código, nombre, modalidad, parte del cuerpo, cantidad y subtotal, y tres campos (editables solo en **En proceso**):

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Técnica** | No | Técnica empleada. Si se deja vacío, el informe dice "No consignada." |
| **Hallazgos** | Sí | Descripción de lo observado. |
| **Impresión diagnóstica** | Sí | Conclusión del estudio. |

- **Guardar informe**: guarda como borrador. Aparece "Informe guardado como borrador." Puede seguir editando.
- **Guardar y validar informe**: guarda y cierra el informe. Aparece "Informe validado. El reporte queda cerrado." El estudio pasa a **Atendido**, la orden a **completada**, y se muestra "Validado por ... · fecha UTC".

Después de validar, pulse **Informe PDF**.

## Documentos que se imprimen

### Ticket

Formato tipo ticket con: datos del hospital, paciente, DNI, historia clínica, tipo de atención, médico solicitante, procedencia, número de cuenta, financiamiento y tecnólogo responsable; la **FECHA PROGRAMADA** y el **N° DE ATENCIÓN** destacados; la lista de estudios con cantidad e importe y el **TOTAL REFERENCIAL**; un código QR con el número de orden y la indicación "Presente este ticket y su DNI en el servicio de Imágenes." Incluye la leyenda "Importe referencial: no es comprobante de pago."

### Informe

Documento **INFORME DE IMAGENOLOGÍA** con: datos del paciente (incluida la edad al estudio), datos del estudio (médico solicitante, procedencia, tipo de atención, fecha programada, hora de toma y tecnólogo responsable), indicación clínica y, por cada estudio, **TÉCNICA**, **HALLAZGOS** e **IMPRESIÓN DIAGNÓSTICA**. Termina con el bloque **INFORME VALIDADO POR** (nombre, profesión / colegiatura, fecha y hora).

!!! info "Normativa"
    El informe indica: "Validación electrónica registrada en el sistema; no constituye firma digital con certificado. Este informe forma parte de la historia clínica del paciente y es confidencial (Ley N° 29733)."

## Anular un estudio

Disponible en **Agendado** y **En proceso**.

1. Escriba el **Motivo de anulación** (obligatorio).
2. Pulse **Anular movimiento**.
3. El estudio pasa a **Anulado** y la orden a **anulada**.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Agendado** | Programado; el estudio aún no se realiza. | **Editar**, **Registrar toma del estudio**, **Anular movimiento**, **Ticket PDF**, **Auditoría**. |
| **En proceso** | Estudio tomado; informe en redacción. | **Guardar informe**, **Guardar y validar informe**, **Anular movimiento**, **Ticket PDF**, **Auditoría**. |
| **Atendido** | Informe validado y cerrado (indicador **Informados**). | **Informe PDF**, **Ticket PDF**, **Auditoría**. |
| **Anulado** | Estudio cancelado. | Solo consulta, **Ticket PDF**, **Auditoría**. |

## Validaciones y mensajes frecuentes

- "No se encontraron órdenes pendientes." — No hay órdenes pendientes con el dato buscado.
- "No se encontraron pacientes. Regístrelo primero en Gestión de Pacientes." — El paciente no está registrado.
- "No repita estudios en la orden" / "No repita estudios" — Hay un estudio duplicado.
- "Seleccione la admisión de emergencia asociada" — Las órdenes de tipo **Emergencia** deben originarse desde la admisión de emergencia; use otro tipo o regístrela desde Emergencia.
- "La orden ya fue procesada o anulada" / "Esta orden ya tiene un movimiento" — La orden ya fue agendada.
- "Debe incluir todos los estudios solicitados en la orden" — No se pueden retirar estudios de la orden.
- "Solo se puede editar un movimiento agendado sin cambios concurrentes" — Ya no está **Agendado** o alguien lo modificó; pulse **Actualizar**.
- "El movimiento cambió. Actualice la pantalla" — Otro usuario lo modificó mientras usted lo tenía abierto.
- "El estudio ya fue tomado o el movimiento está cerrado" — La toma ya se registró.
- "Registre hallazgos e impresión diagnóstica de todos los estudios." — Falta completar algún estudio.
- "Solo se puede editar el informe en proceso; actualice si hubo cambios" — El estudio no está **En proceso** o cambió.
- "Debe registrar la toma del estudio antes de validar" — Primero pulse **Registrar toma del estudio**.
- "No se puede anular un movimiento cerrado" — **Atendido** y **Anulado** no se anulan.
- "Indique el motivo de anulación" — Escriba el motivo.
- "El informe se emite después de validar todos los estudios" — El PDF del informe solo existe para estudios **Atendido**.
- "Acote los filtros: el reporte admite hasta 10000 registros" — Agregue filtros antes de exportar.
