# Referencias

Permite consultar todas las referencias del hospital, generar referencias para pacientes derivados desde Emergencia, registrar la respuesta del establecimiento destino y la contrarreferencia, descargar el comprobante y exportar el listado.

**Ruta de menú:** Portal Hospital › Referencias › Referencias
**Permiso necesario:** módulo *Referencias* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Referencias** y tiene:

- **Botones de cabecera:**
    - **Actualizar**: vuelve a cargar la lista.
    - **Exportar CSV**: descarga el listado en un archivo CSV.
    - **Admitir desde Emergencia**: abre el formulario para generar una referencia de un paciente derivado desde Emergencia.
- **Panel de búsqueda:**
    - **Buscar paciente / N.° referencia**: busca por nombres, apellidos, DNI del paciente o número de referencia.
    - **Estado**: **Todos**, **Enviada**, **Aceptada**, **Rechazada** o **Contrarreferida**.
    - Botón **Buscar**.
- **Tabla de resultados**, con el total de registros encontrados y paginación de 20 en 20 (**Anterior** / **Siguiente**):

| Columna | Qué muestra |
|---|---|
| **N.°** | Número de referencia. |
| **Paciente** | Nombre del paciente. |
| **Origen** | **EMERGENCIA** o **CONSULTA_EXTERNA**, según dónde se originó la referencia. |
| **Destino** | Establecimiento externo o hospital del sistema al que se refiere. |
| **Estado** | Estado de la referencia (ver [Estados](#estados)). |
| **Fecha** | Fecha de registro. |
| (acciones) | El icono del ojo (ver detalle) y el icono de descarga (comprobante PDF). |

Si no hay resultados, la tabla muestra **Sin referencias.**

## Admitir una referencia derivada de Emergencia

Use esta opción para concretar la referencia de un paciente que el médico de emergencia derivó con destino **Referencia**.

1. Haga clic en **Admitir desde Emergencia**. Se abre la sección **Admitir referencia derivada de Emergencia**.
2. Haga clic en el paciente que desea referir. Cada opción muestra el número de cuenta de emergencia, el nombre y el DNI. Si no hay pacientes, aparece **No hay pacientes de Emergencia esperando referencia.**
3. Elija el **Tipo de destino** y complete los demás campos (tabla siguiente).
4. Haga clic en **Generar referencia**.
5. Aparece "Referencia generada." La referencia se agrega a la lista con estado **enviada**, y el paciente pasa a **Completado** en la cola [Emergencia › Referencias](../emergencia/referencias.md).

Para cerrar el formulario sin guardar, haga clic en **Cerrar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo de destino** | Sí | **IPRESS externo** (establecimiento fuera del sistema) u **Hospital del sistema**. |
| **Establecimiento destino** | Sí, si es IPRESS externo | Nombre del establecimiento destino. |
| **Código RENIPRESS (opcional)** | No | Código RENIPRESS del establecimiento externo (hasta 20 caracteres). |
| **Hospital destino** | Sí, si es Hospital del sistema | Hospital de la lista de hospitales disponibles en el sistema. |
| **Especialidad destino** | No | Especialidad a la que se refiere al paciente. |
| **Diagnóstico** | No | Diagnóstico CIE-10 activo del hospital, o **Sin especificar**. |
| **Motivo** | Sí | Motivo de la referencia. |

## Consultar el detalle de una referencia

1. En la tabla, haga clic en el icono del ojo de la referencia.
2. Se abre el panel de detalle con:
    - Número de referencia, paciente, historia clínica (**HC**) y estado.
    - **Origen**, **Destino** (con el tipo **INTERNO** o **EXTERNO**) y **Especialidad**.
    - **Diagnóstico** y **Motivo**.
    - **Resolución**, si ya se registró una observación de resolución.
    - Sección **Contrarreferencia**, si la referencia ya fue contrarreferida.
3. Para cerrar el detalle, haga clic en **Cerrar**.

Según el estado, el detalle muestra los formularios para registrar la resolución o la contrarreferencia.

## Registrar la resolución del destino

Disponible solo cuando la referencia está en estado **enviada**.

1. Abra el detalle de la referencia.
2. En **Resolución**, elija **Aceptada por el destino** o **Rechazada**.
3. Si lo necesita, escriba una **Observación** (hasta 2000 caracteres).
4. Haga clic en **Registrar resolución**.
5. Aparece "Resolución registrada." y la referencia cambia de estado.

## Registrar la contrarreferencia

Disponible cuando la referencia está en estado **enviada** o **aceptada**.

1. Abra el detalle de la referencia.
2. En la sección **Registrar contrarreferencia**, complete los campos de la tabla siguiente.
3. Haga clic en **Registrar contrarreferencia**.
4. Aparece "Contrarreferencia registrada." y la referencia pasa a **contrarreferida**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Fecha** | Sí | Fecha de la contrarreferencia. Por defecto, la fecha de hoy. |
| **Profesional receptor** | Sí | Nombre del profesional que recibe la contrarreferencia. |
| **Diagnóstico** | No | Diagnóstico CIE-10 activo del hospital, o **Sin especificar**. |
| **Resumen** | Sí | Resumen de la contrarreferencia (hasta 4000 caracteres). |

## Descargar el comprobante de referencia

En la tabla, haga clic en el icono de descarga de la referencia. Se descarga el archivo PDF de la referencia con los datos del paciente, el número de referencia, el destino, la especialidad, el diagnóstico, el estado, quién la registró, la fecha y el motivo. Si la referencia fue contrarreferida, el PDF incluye también la sección de contrarreferencia.

## Exportar el listado

Haga clic en **Exportar CSV**. Se descarga el archivo con las referencias del hospital (número, fecha, paciente, DNI, origen, tipo y nombre del destino, especialidad, estado y quién la registró).

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **enviada** | La referencia fue generada y espera respuesta del destino. | Registrar la resolución o la contrarreferencia. |
| **aceptada** | El establecimiento destino aceptó al paciente. | Registrar la contrarreferencia. |
| **rechazada** | El establecimiento destino rechazó la referencia. | Solo consultar. |
| **contrarreferida** | Se registró la contrarreferencia del paciente. | Solo consultar. |

## Validaciones y mensajes frecuentes

- "Indique el establecimiento destino (IPRESS externo u hospital del sistema)" — complete **Establecimiento destino** (o **Código RENIPRESS**) para un IPRESS externo, o elija el **Hospital destino**.
- "Este destino de emergencia no corresponde a referencia" — el paciente elegido no fue derivado con destino **Referencia**.
- "Este destino ya fue resuelto" — el paciente ya tiene la referencia generada. Actualice la lista.
- "Esta atención de emergencia ya generó una referencia" — no se puede generar una segunda referencia para la misma atención.
- "Seleccione un diagnóstico activo de este hospital" — el diagnóstico elegido no está activo. Elija otro o deje **Sin especificar**.
- "Hospital destino no válido" — el hospital elegido no está disponible. Elija otro de la lista.
- "Solo se puede aceptar o rechazar una referencia recién enviada" — la referencia ya fue resuelta o contrarreferida.
- "No se puede registrar contrarreferencia de una referencia rechazada o ya contrarreferida" — revise el estado de la referencia.
- "Acote los filtros: el reporte admite hasta 10000 registros" — la exportación supera el límite permitido.
- "No se pudo completar la operación." — error general. Vuelva a intentarlo; si persiste, comuníquese con soporte.

!!! note "Nota"
    Las referencias originadas en Consulta Externa también aparecen en esta lista y se gestionan (resolución, contrarreferencia, comprobante) de la misma manera.
