# Hospitalizaciones

Pantalla principal del módulo. Desde aquí se admite a los pacientes derivados de Emergencia, se consulta la ficha de cada hospitalización y se registra el alta.

**Ruta de menú:** Portal Hospital › Hospitalizacion › Hospitalizaciones
**Permiso necesario:** módulo *Hospitalizacion* habilitado en su perfil.

## Vista general de la pantalla

- **Cabecera:** título **Hospitalización · Hospitalizaciones** y los botones **Actualizar** y **Admitir desde Emergencia**.
- **Pestañas:** **Hospitalizaciones**, **Seguimiento Paciente**, **Censo Diario**, **Interconsultas**, **Consentimientos**.
- **Búsqueda:**
    - **Buscar paciente / N.° hospitalización**: acepta nombres, apellidos, DNI o el número de hospitalización.
    - **Estado**: **Todos**, **Internado** o **Alta**.
    - Botón **Buscar**.
- **Tabla de resultados** (con el total de registros arriba), ordenada de la más reciente a la más antigua:

| Columna | Contenido |
|---|---|
| **N.° hospitalización** | Número generado por el sistema al admitir. |
| **Paciente** | Nombre completo. |
| **Cama** | Código de la cama asignada. |
| **Origen** | EMERGENCIA o CONSULTA_EXTERNA, según de dónde vino el paciente. |
| **Ingreso** | Fecha y hora de ingreso. |
| **Estado** | internado, alta o fallecido. |
| **Acciones** | Icono del ojo (Ver) para abrir la ficha. |

- Debajo de la tabla: botones **Anterior** y **Siguiente** para cambiar de página (20 registros por página).

## Admitir un paciente desde Emergencia

Solo aparecen los pacientes a los que el médico de Emergencia les indicó destino de hospitalización y que todavía no tienen cama.

1. Haga clic en **Admitir desde Emergencia**. Se abre el panel **Admitir paciente derivado de Emergencia**.
2. Haga clic sobre el paciente en la lista (cada botón muestra número de cuenta de Emergencia, nombre y DNI). Si no hay ninguno, verá el mensaje "No hay pacientes de Emergencia esperando cama.".
3. Complete los campos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Cama disponible** | Sí | Solo se listan camas en estado Disponible. Se muestra el código de la cama y su servicio. |
| **Especialidad de ingreso** | No | Especialidad responsable. Puede dejar **Sin especificar**. |

4. Haga clic en **Admitir**. Verá el mensaje "Paciente admitido.".

Al admitir, el sistema:

- Genera el **N.° hospitalización**.
- Cambia la cama a **Ocupada** (se refleja en el [Panel de Camas](panel-camas.md)).
- Marca como resuelto el destino de Emergencia del paciente.

Para cerrar el panel sin admitir, haga clic en **Cerrar**.

## Ver la ficha de una hospitalización

Haga clic en el icono del ojo (Ver) de la fila. Debajo de la tabla se abre la ficha con:

- **Encabezado:** número de hospitalización, paciente, historia clínica (HC), cama y estado.
- **Datos generales:** origen, especialidad, diagnóstico de ingreso, fecha de ingreso y, si aplica, fecha de alta y **Resumen de alta**.
- **Notas de evolución:** ver [Seguimiento Paciente](seguimiento-paciente.md).
- **Interconsultas**, **Consentimientos informados** y el bloque de **Alta** (se describen a continuación).

Para cerrar la ficha, haga clic en **Cerrar**.

## Registrar una nota de evolución

Mientras la hospitalización esté en estado internado, al final de la sección **Notas de evolución** aparece el formulario de nota. Su uso se explica en [Seguimiento Paciente](seguimiento-paciente.md#registrar-una-nota-de-evolucion).

## Solicitar una interconsulta

Cada hospitalización admite **una sola interconsulta**. El formulario solo aparece si la hospitalización está internada y aún no tiene interconsulta.

1. En la sección **Interconsultas** de la ficha, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Especialidad** | Sí | Especialidad a la que se pide la opinión. |
| **Urgente** | No | **No** (por defecto) o **Sí**. |
| **Motivo** | Sí | Razón de la interconsulta (hasta 4000 caracteres). |

2. Haga clic en **Solicitar interconsulta**. Verá "Interconsulta solicitada.".

La interconsulta aparece en la tabla de la ficha (**Especialidad**, **Motivo**, **Urgente**, **Estado**) y en la pantalla [Interconsultas](interconsultas.md).

## Registrar un consentimiento informado

Disponible mientras la hospitalización esté internada.

1. En la sección **Consentimientos informados**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Procedimiento** | Sí | Nombre del procedimiento autorizado (hasta 255 caracteres). |
| **Fecha** | Sí | Por defecto, la fecha de hoy. |
| **Riesgos y beneficios explicados** | Sí | Lo que se explicó al paciente o representante (hasta 4000 caracteres). |
| **Firmante** | Sí | Nombre de quien firma. |
| **Documento firmante** | Sí | Documento de identidad del firmante (hasta 20 caracteres). |
| **Relación** | Sí | **Paciente** o **Representante**. |
| **Testigo (opcional)** | No | Nombre del testigo. |

2. Haga clic en **Registrar consentimiento**. Verá "Consentimiento registrado.".

El sistema asigna un número de consentimiento y registra como médico responsable al empleado vinculado a su cuenta.

### Descargar el comprobante en PDF

En la tabla de consentimientos, haga clic en el icono de descarga (PDF). Se descarga el archivo con los datos del consentimiento, el médico responsable y los riesgos y beneficios explicados.

### Revocar un consentimiento

Solo se pueden revocar consentimientos en estado **registrado**.

1. Haga clic en el icono de la X (Revocar) de la fila.
2. Escriba el **Motivo de revocación** (obligatorio).
3. Haga clic en **Revocar**. Verá "Consentimiento revocado.". Para desistir, haga clic en **Cancelar**.

## Dar de alta

1. Al final de la ficha, escriba el **Resumen de alta** (opcional, hasta 4000 caracteres).
2. Haga clic en **Dar de alta**. Verá "Alta registrada.".

Al dar de alta, la hospitalización pasa a estado **alta**, se registra la fecha de alta y la cama vuelve a **Disponible**. Ya no se pueden agregar notas ni interconsultas.

!!! warning "Importante"
    El alta se registra en cuanto pulsa el botón; no hay un paso de confirmación adicional. Revise el resumen antes de hacer clic.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **internado** | El paciente ocupa una cama. | Notas de evolución, interconsulta, consentimientos, alta. |
| **alta** | La estancia terminó. | Solo consulta y descarga de consentimientos. |
| **fallecido** | Se emitió un certificado de defunción desde esta hospitalización. | Solo consulta. |

## Validaciones y mensajes frecuentes

- "La cama … no está disponible (estado actual: …)" — otra persona ocupó la cama mientras usted completaba el formulario. Pulse **Actualizar**, abra de nuevo **Admitir desde Emergencia** y elija otra cama.
- "Este destino ya fue resuelto" / "Esta atención de emergencia ya generó una hospitalización" — el paciente ya fue admitido por otro usuario.
- "Seleccione una especialidad activa de este hospital" — la especialidad elegida fue desactivada; elija otra.
- "Esta hospitalización ya tiene una interconsulta activa" — solo se permite una interconsulta por hospitalización.
- "No se pueden solicitar interconsultas en una hospitalización con alta" / "No se pueden agregar notas a una hospitalización con alta".
- "La cuenta debe estar vinculada a un empleado para registrar consentimientos" — su usuario no está asociado a un empleado; solicítelo al administrador.
- "Esta hospitalización ya tiene alta registrada" / "Este consentimiento ya fue revocado".

## Consejos

!!! tip "Consejo"
    Las cuentas de enfermería no ven los formularios de interconsulta, consentimiento ni alta: esas acciones corresponden al médico.
