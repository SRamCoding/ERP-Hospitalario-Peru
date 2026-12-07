# Órdenes clínicas de la atención

Desde la [Atención médica](atencion-medica.md) el médico genera los documentos que el paciente necesita: receta, orden de laboratorio, orden de imagen, interconsulta, referencia y hospitalización. Cada documento se genera **una sola vez por atención** y debe estar generado antes de cerrar la atención.

**Ruta de menú:** Portal Hospital › Consulta Externa › Registro de atenciones › **Atender paciente** › recuadro **Órdenes clínicas**
**Permiso necesario:** módulo *Consulta Externa* habilitado y ser el médico programado para la cita (ver [Quién puede registrar y cerrar la atención](atencion-medica.md#quien-puede-registrar-y-cerrar-la-atencion)).

## Cómo se habilita cada documento

| Documento | Se habilita cuando... |
|---|---|
| **Receta de Farmacia** | Se marca la casilla **Farmacia** y se guarda. |
| **Orden de Laboratorio** | Se marca **Laboratorio** y se guarda. |
| **Orden de Imagen** | Se marca **Imágenes** y se guarda. |
| **Interconsulta** | Se marca **Interconsulta** y se guarda. |
| **Referencia** | El **Destino de Atención** es **Referencia** y se guarda. |
| **Hospitalización** | El **Destino de Atención** es **Hospitalización** y se guarda. |

Pasos generales:

1. En **Órdenes clínicas**, marque las casillas necesarias y/o elija el destino en **Datos Clínicos**.
2. Haga clic en **Guardar y habilitar órdenes**.
3. Los recuadros de cada documento aparecen debajo, con la etiqueta **Pendiente**.
4. Complete cada recuadro y pulse su botón de generar.
5. Al generarse, la etiqueta cambia (por ejemplo, **Receta Generada** u **Orden Generada**) y se muestra el número del documento.

!!! warning "Importante"
    Si la atención tiene cambios sin guardar en las casillas o el destino, o si ya está cerrada, los recuadros muestran un aviso como *"No hay un documento disponible. Guarda los cambios de la atención antes de generar órdenes; una atención cerrada permite solo consulta."* y no permiten generar.

!!! note "Nota"
    Un documento generado no se puede quitar: no podrá desmarcar su casilla ni cambiar el destino que lo originó.

## Receta de Farmacia

Recuadro **Receta de Farmacia** — *Medicamentos prescritos para el paciente*.

### Generar la receta

1. En **Buscar Medicamento**, escriba al menos 2 caracteres del código, nombre o DCI.
2. Haga clic en el medicamento en la lista (se muestran código, nombre, concentración y DCI).
3. El medicamento se agrega a **Medicamentos prescritos**. No se puede agregar dos veces el mismo.
4. Complete los datos de cada medicamento (ver tabla).
5. Para quitar un medicamento, haga clic en el icono de la X.
6. Haga clic en **Generar Receta**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Cantidad** | Sí | Mínimo 1. Por defecto 1. |
| **Dosis** | Sí, si no hay **Indicaciones** | Ejemplo en pantalla: *1 tableta*. |
| **Frecuencia** | Sí, si no hay **Indicaciones** | Ejemplo en pantalla: *cada 8 horas*. |
| **Duración (días)** | No | Mínimo 1. |
| **Indicaciones** | Sí, si falta **Dosis** o **Frecuencia** | Instrucciones completas para el paciente. |

Regla: cada medicamento debe tener **Dosis y Frecuencia juntas**, o bien **Indicaciones** completas. Mientras falte, los campos se marcan con asterisco y aparece *"Completa Dosis y Frecuencia, o escribe Indicaciones completas."* El botón **Generar Receta** se activa solo cuando todo está completo.

### Receta generada

Se muestra **Receta N°** con su número, el estado de entrega (**Pendiente de entrega** o **✓ Entregado**, según lo registre Farmacia) y la lista de medicamentos con su cantidad e indicaciones.

### Mensajes

- *"Todos los medicamentos deben tener cantidad"* / *"Todos los medicamentos deben tener una cantidad válida"*.
- *"Completa Dosis + Frecuencia (o Indicaciones) de cada medicamento"*.
- *"La receta debe tener al menos un medicamento"*.
- *"Seleccione la prestación Farmacia y guarde la atención antes de generar una receta"*.
- *"Esta atencion ya tiene una receta generada"*.
- *"Seleccione medicamentos activos de este hospital."*
- *"Documente dosis y frecuencia o las indicaciones completas de cada medicamento."*

## Orden de Laboratorio

Recuadro **Orden de Laboratorio** — *Exámenes solicitados para el paciente*.

### Generar la orden

1. En **Buscar Examen**, escriba al menos 2 caracteres del código o nombre.
2. Haga clic en el examen (se muestran código, nombre, categoría y, si aplica, *(requiere ayuno)*).
3. El examen se agrega a **Exámenes seleccionados**. Para quitarlo, use el icono de la X.
4. Opcionalmente, escriba la **Indicación Clínica** (motivo del estudio, sospecha diagnóstica).
5. Haga clic en **Generar Orden**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| Exámenes | Sí, al menos uno | Seleccionados desde **Buscar Examen**, sin repetir. |
| **Indicación Clínica** | No | Motivo del estudio. |

### Orden generada

Aparece *"Orden de laboratorio generada correctamente"* y el recuadro muestra **Orden N°**, el estado de la orden, la lista de exámenes y la indicación clínica.

### Mensajes

- *"La orden debe tener al menos un examen"*.
- *"Seleccione exámenes sin duplicados"*.
- *"Examen no disponible en este hospital"*.
- *"Seleccione la prestación LABORATORIO y guarde la atención"*.
- *"Esta atencion ya tiene una orden de laboratorio generada"*.

## Orden de Imagen

Recuadro **Orden de Imagen** — *Estudios de imagenología solicitados*.

### Generar la orden

1. En **Buscar Estudio**, escriba al menos 2 caracteres del código o nombre.
2. Haga clic en el estudio (se muestran código, nombre, modalidad y, si aplica, *(con contraste)*).
3. El estudio se agrega a **Estudios seleccionados**. Para quitarlo, use el icono de la X.
4. Opcionalmente, escriba la **Indicación Clínica**.
5. Haga clic en **Generar Orden**.

### Orden generada

Aparece *"Orden de imagen generada correctamente"*. El recuadro muestra **Orden N°**, el estado de la orden y de cada estudio:

| Estado | Significado |
|---|---|
| **Pendiente** | Solicitada, aún no procesada por Imágenes. |
| **Confirmada** | Aceptada por el servicio. |
| **Programada** | Con fecha asignada. |
| **Realizada** | Estudio realizado. |
| **Cancelada** / **Rechazada** | No se realizará. |

### Mensajes

- *"La orden debe tener al menos un examen"*.
- *"Seleccione estudios de imagen sin duplicados."*
- *"Estudio de imagen no disponible en este hospital."*
- *"Seleccione la prestación IMAGEN y guarde la atención"*.
- *"Esta atencion ya tiene una orden de imagen generada"*.

## Interconsulta

Recuadro **Interconsulta** — *Solicitud a otra especialidad*.

### Generar la interconsulta

1. Elija la **Especialidad Destino \***.
2. Escriba el **Motivo \***.
3. Marque **Urgente** si corresponde.
4. Haga clic en **Generar Interconsulta** (se activa cuando hay especialidad y motivo).

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Especialidad Destino** | Sí | Especialidad activa del hospital. |
| **Motivo** | Sí | Motivo de la interconsulta. |
| **Urgente** | No | Marca la solicitud como prioritaria. |

### Interconsulta generada

Aparece *"Interconsulta generada correctamente"*. El recuadro muestra **Interconsulta N°**, el estado, **Especialidad Destino**, **Motivo** y, si aplica, **Urgente**. Mientras está **Pendiente**, indica *"Quedó registrada en Admisión para ser programada."*; los médicos de la especialidad destino la ven en su [Bandeja electronica](bandeja-electronica.md).

### Mensajes

- *"Documente el motivo de la interconsulta."*
- *"Seleccione una especialidad activa de este hospital."*
- *"Seleccione la prestación INTERCONSULTA y guarde la atención"*.
- *"Esta atencion ya tiene una interconsulta generada"*.
- *"No se pudieron cargar las especialidades disponibles."*

## Referencia

Recuadro **Referencia** — *Envío del paciente a otro establecimiento*. Aparece cuando el **Destino de Atención** es **Referencia**.

### Generar la referencia

1. Elija el tipo de destino con los botones **Hospital de nuestro sistema** o **IPRESS externo** (por defecto, IPRESS externo).
2. Complete los datos del destino:
    - **Hospital de nuestro sistema**: elija el **Hospital Destino \***.
    - **IPRESS externo**: escriba el **Código RENIPRESS** (opcional) y el **Nombre del IPRESS \***.
3. Opcionalmente, escriba la **Especialidad Destino** (ejemplo: *Cardiología*).
4. Escriba el **Motivo \***.
5. Haga clic en **Generar Referencia** (se activa cuando hay motivo y destino).

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Hospital Destino** | Sí, si elige **Hospital de nuestro sistema** | Otro hospital que usa el sistema. |
| **Código RENIPRESS** | No | Código del establecimiento externo. |
| **Nombre del IPRESS** | Sí, si elige **IPRESS externo** | Nombre del establecimiento de salud. |
| **Especialidad Destino** | No | Texto libre. |
| **Motivo** | Sí | Motivo de la referencia. |

### Referencia generada

Aparece *"Referencia generada correctamente"*. El recuadro muestra **Referencia N°**, estado, **Hospital Destino**, **RENIPRESS**, **Especialidad**, **Diagnóstico** (si lo hay) y **Motivo**. Si está **Pendiente**, indica *"Referencia pendiente de aprobación."*

### Mensajes

- *"Debe indicar un hospital de destino o el nombre del IPRESS externo"*.
- *"El destino de la atencion debe ser REFERENCIA"* — Elija **Referencia** como destino y guarde.
- *"Esta atencion ya tiene una referencia generada"*.

## Hospitalización

Recuadro **Hospitalización** — *Asignación de cama e ingreso del paciente*. Aparece cuando el **Destino de Atención** es **Hospitalización**.

### Registrar el ingreso

1. Elija la **Cama Disponible \***. La lista muestra código, nombre y tipo de cama. Si no hay camas, aparece *"No hay camas disponibles en este momento."*
2. Opcionalmente, elija la **Especialidad de Ingreso** (o deje **Sin especificar**).
3. Opcionalmente, busque y elija el **Diagnóstico de Ingreso (CIE-10)** escribiendo al menos 2 caracteres.
4. Haga clic en **Registrar Ingreso**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Cama Disponible** | Sí | Solo camas en estado disponible. |
| **Especialidad de Ingreso** | No | Especialidad que solicita la hospitalización. |
| **Diagnóstico de Ingreso (CIE-10)** | No | Un diagnóstico activo del catálogo. |

Al registrar, la cama pasa a ocupada y el recuadro muestra **N°** de hospitalización, estado **🛏️ Internado**, **Cama**, **Ingreso** (fecha y hora), **Especialidad** y **Diagnóstico de Ingreso**.

### Dar de alta desde la atención

Mientras el paciente figure como **Internado**, aparece el botón **Dar de Alta**. Al pulsarlo, la cama queda disponible, aparece *"✅ Alta registrada. La cama quedó disponible."* y el sistema vuelve a la lista de atenciones.

### Mensajes

- *"Debes seleccionar una cama"*.
- *"La cama ... no esta disponible (estado actual: ...)"* — Otra persona ocupó la cama; elija otra.
- *"Cama no encontrada"*.
- *"Esta atencion ya tiene una hospitalizacion registrada"*.
- *"Esta hospitalizacion ya tiene alta registrada"*.
- *"No se pudieron cargar las camas disponibles"*.

## Mensajes comunes a todos los documentos

- *"Debe registrar la atencion medica antes de generar ..."* — Guarde primero la atención.
- *"La atención está cerrada; no puede generar documentos nuevos."* — La atención ya fue firmada.
- *"Solo el médico programado con colegiatura y habilitación registrada puede modificar o cerrar la atención."* — Solo el médico responsable puede generar documentos.
- *"No se pudo cargar el documento. Recarga la página para reintentar."* — Error al consultar un documento ya generado.

!!! tip "Consejo"
    Recuerde que el cierre de la atención exige que **todos** los documentos habilitados estén generados. Si ya no necesita una prestación y aún no generó su documento, desmarque la casilla y guarde antes de cerrar.
