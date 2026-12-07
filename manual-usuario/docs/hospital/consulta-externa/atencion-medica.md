# Atención médica

Pantalla donde el médico documenta la consulta: antecedentes, signos vitales del triaje, datos clínicos, diagnósticos CIE-10, destino del paciente y órdenes. Al terminar, el médico **cierra la atención con su PIN de firma**. Después del cierre, la atención ya no se puede modificar.

**Ruta de menú:** Portal Hospital › Consulta Externa › Registro de atenciones › icono **Atender paciente** (o, desde el historial, **Ver / Editar atención**)
**Permiso necesario:** módulo *Consulta Externa* habilitado en su perfil y ser el médico programado para la cita (ver abajo).

## Quién puede registrar y cerrar la atención

Cualquier usuario con el módulo puede **abrir y consultar** la atención, pero solo puede **guardar, generar órdenes y cerrar** el médico que cumple **todas** estas condiciones:

- Tiene una cuenta médica activa en el Portal Hospital.
- Su cuenta está vinculada a su ficha de empleado (desde SIGARH › Mantenimiento › Usuarios).
- Su ficha de empleado está activa y su profesión es de médico.
- Es el **médico programado** en la programación de esa cita.
- Tiene registrada la **habilitación del colegio** y su **número de CMP o de colegiatura**.
- Para cerrar, además, tiene configurado su **PIN de firma** en **Mi Perfil** (ver [Configurar el PIN de firma](#configurar-el-pin-de-firma)).

Si no cumple las condiciones, al abrir la atención aparece un recuadro de aviso con el motivo, por ejemplo *"Solo el médico programado con colegiatura y habilitación registrada puede modificar o cerrar la atención."*, seguido de la indicación: *"En SIGARH → Mantenimiento → Usuarios, asigna el perfil hospitalario del médico y vincula el empleado que figura en la programación. Ingresa con esa cuenta para registrar y cerrar la atención."* En ese caso los botones de guardar y cerrar quedan desactivados.

## Antes de empezar

- La cita debe estar **confirmada** (ver [Citas por Confirmar](citas-por-confirmar.md)).
- La cita debe tener **triaje registrado** (ver [Registro de Triaje](registro-de-triaje.md)). Sin triaje el sistema no permite registrar la atención.

## Vista general de la pantalla

En la parte superior se ve la ruta **Atenciones Médicas › Registrar Atención** (si la atención aún no existe) o **› Editar Atención** (si ya fue guardada). El título es el nombre del paciente y, debajo, la especialidad y el estado: **Pendiente de firma** o **✓ Firmada**.

La pantalla se organiza en recuadros, de arriba hacia abajo:

| Recuadro | Contenido |
|---|---|
| **Información del Paciente** | **Paciente**, **DNI**, **Edad**, **Médico**, **Especialidad** y **Estado** (**Pendiente** o **Firmada**). Solo lectura. |
| **Antecedentes Personales** | Seis campos de antecedentes y el botón **Guardar Antecedentes**. |
| **Signos Vitales** | Valores del triaje. Solo lectura. |
| **Datos Clínicos** | Motivo, anamnesis, examen, diagnósticos CIE-10, plan, observaciones y destino. |
| **Órdenes clínicas** | Prestaciones a solicitar, botón **Guardar y habilitar órdenes** e **Indicaciones de alta**. |
| Documentos de la atención | Aparecen según lo elegido: **Receta de Farmacia**, **Hospitalización**, **Orden de Laboratorio**, **Orden de Imagen**, **Interconsulta**, **Referencia**. Ver [Órdenes clínicas](ordenes-clinicas.md). |
| Aviso de cierre | Explica el alcance del cierre y, si ya se cerró, muestra el responsable y su colegiatura. |
| Botones de acción | **Volver**, **Registrar Atención** / **Guardar Cambios**, **Cerrar atención**, **Descargar Ficha PDF**. |

En el lado derecho hay cuatro recuadros de ayuda:

- **Información**: recordatorios (el motivo de consulta es obligatorio, los diagnósticos se buscan en el catálogo CIE-10, firmar bloquea la edición, etc.).
- **Resumen de la Atención**: paciente, motivo (abreviado), número de diagnósticos, destino y estado.
- **Consejo**: completar todos los campos clínicos antes de firmar.
- **Estado del Formulario**: **Campos completos** (de 5), número de **Diagnósticos** y **Estado**.

## Antecedentes Personales

| Campo | Obligatorio para guardar | Obligatorio para cerrar | Descripción |
|---|---|---|---|
| **Quirúrgico** | No | Sí | Procedimientos quirúrgicos previos. |
| **Patológico** | No | Sí | Enfermedades crónicas o patologías. |
| **Alergias** | No | Sí | Alergias conocidas. |
| **Obstétricos** | No | Sí | Fórmula obstétrica (ejemplo en pantalla: *G:0 P:0-0-0-0*). |
| **Familiares** | No | Sí | Antecedentes familiares relevantes. |
| **Otros** | No | Sí | Otra información relevante. |

- Cuando la atención es nueva, los campos se llenan con los antecedentes que figuran en la ficha del paciente. Revíselos y ajústelos.
- Lo que guarde aquí queda documentado **en esta atención** (como estaban en el momento de la consulta).
- Para cerrar la atención **los seis campos deben tener texto**. Si un antecedente no aplica o el paciente no refiere, escríbalo expresamente (por ejemplo, "No refiere" o "No aplica").
- Puede guardar solo los antecedentes con **Guardar Antecedentes** (aparece *"Antecedentes actualizados correctamente"*). Si la atención aún no existe, este botón registra la atención completa, por lo que antes debe tener escrito el **Motivo de Consulta**.

!!! note "Nota"
    En atenciones antiguas puede aparecer el aviso *"Esta atención antigua no conserva antecedentes por consulta. No se reconstruyen con los datos actuales del paciente."*

## Signos Vitales

Muestra lo registrado en triaje: **Presión Arterial**, **Temperatura**, **Frec. Cardiaca**, **Frec. Respiratoria**, **Peso**, **Talla**, **IMC** y **SO₂**. No se edita desde aquí; si hay un error, enfermería debe corregirlo en [Registro de Triaje](registro-de-triaje.md) antes de que se cierre la atención.

Si la cita no tiene triaje, aparece *"⚠️ No se registró triaje para esta cita."*

## Datos Clínicos

| Campo | Obligatorio para guardar | Obligatorio para cerrar | Descripción |
|---|---|---|---|
| **Motivo de Consulta** | Sí | Sí | Motivo por el cual el paciente acude a consulta. |
| **Enfermedad actual / Anamnesis** | No | Sí | Inicio, tiempo de enfermedad, síntomas, evolución y funciones biológicas relevantes. |
| **Examen Clínico** | No | Sí | Hallazgos del examen clínico. |
| **Diagnósticos CIE-10** | No | Sí, al menos uno | Ver [Agregar diagnósticos CIE-10](#agregar-diagnosticos-cie-10). |
| **Plan de Tratamiento** | No | Sí | Plan de tratamiento y manejo del paciente. |
| **Observaciones** | No | No | Observaciones adicionales. |
| **Destino de Atención** | Sí (por defecto **Alta / Domicilio**) | Sí | **Alta / Domicilio**, **Hospitalización** o **Referencia**. |

### Agregar diagnósticos CIE-10

1. En **Diagnósticos CIE-10**, escriba al menos 2 caracteres del código o de la descripción en la casilla *Buscar código o descripción...*.
2. Haga clic en el diagnóstico deseado de la lista de resultados.
3. El diagnóstico se agrega con su código y descripción. Por defecto queda como **Definitivo**.
4. Cambie el tipo si corresponde: **Presuntivo**, **Definitivo** o **Repetitivo**.
5. Para quitarlo, haga clic en el icono de la X junto al diagnóstico.
6. Repita para cada diagnóstico. No se puede agregar dos veces el mismo.

Los diagnósticos se guardan junto con la atención al pulsar **Registrar Atención**, **Guardar Cambios** o **Guardar y habilitar órdenes**.

!!! note "Nota"
    Solo se pueden usar diagnósticos activos del catálogo CIE-10 del hospital.

## Órdenes clínicas

En este recuadro el médico elige las prestaciones que necesita el paciente. Se pueden combinar con cualquier destino.

| Casilla | Documento que habilita |
|---|---|
| **Farmacia** | **Receta de Farmacia** |
| **Laboratorio** | **Orden de Laboratorio** |
| **Imágenes** | **Orden de Imagen** |
| **Interconsulta** | **Interconsulta** |

Además, el **Destino de Atención** habilita su propio documento:

| Destino | Documento que habilita |
|---|---|
| **Hospitalización** | **Hospitalización** (asignación de cama) |
| **Referencia** | **Referencia** |
| **Alta / Domicilio** | Campo **Indicaciones de alta** (dentro de este mismo recuadro). |

Para habilitar los documentos:

1. Marque las casillas que correspondan y/o elija el **Destino de Atención**.
2. Haga clic en **Guardar y habilitar órdenes**.
3. Aparecen debajo los recuadros de cada documento. Complételos y genérelos como se explica en [Órdenes clínicas de la atención](ordenes-clinicas.md).

!!! warning "Importante"
    Si cambia una casilla o el destino y no guarda, los documentos quedan bloqueados y aparece *"Guarda la atención para habilitar las órdenes seleccionadas."* Guarde siempre después de cambiar la selección.

Si el destino es **Alta / Domicilio**, complete **Indicaciones de alta** (indicaciones, seguimiento y signos de alarma). Es obligatorio para cerrar.

!!! note "Nota"
    Una vez generado un documento, ya no puede desmarcar su prestación ni cambiar el destino que lo originó. El sistema responde *"Ya existe un documento de ...; no puede quitarlo de esta atención."*

## Registrar y guardar la atención

1. Complete los antecedentes, los datos clínicos y los diagnósticos.
2. Haga clic en **Registrar Atención** (la primera vez) o **Guardar Cambios** (las siguientes).
3. Aparece *"Guardado correctamente"*. La atención queda en estado **Pendiente** (borrador) y puede seguir editándola.

Puede guardar tantas veces como necesite mientras la atención no esté cerrada. Para volver a la lista sin cerrar, haga clic en **Volver**.

## Cerrar (firmar) la atención

El cierre identifica al médico responsable, bloquea la edición y marca la cita como atendida.

1. Verifique que todo esté completo (ver la lista de requisitos más abajo).
2. Haga clic en **Cerrar atención**. El sistema primero guarda los cambios pendientes.
3. Se abre la ventana **Confirmar firma** con el texto *"Ingresa tu PIN de firma electrónica para cerrar esta atención"*.
4. Escriba su **PIN (6 dígitos)**.
5. Haga clic en **Confirmar y cerrar** (o pulse Enter). El botón solo se activa cuando el PIN tiene 6 dígitos.
6. Aparece *"✅ Atención cerrada correctamente. Ya no se puede editar."* y, tras un momento, el sistema vuelve a la lista de atenciones.

Para no cerrar todavía, haga clic en **Cancelar** en la ventana.

### Requisitos para poder cerrar

El sistema verifica, en este orden, que:

| Requisito | Mensaje si falta |
|---|---|
| La atención no esté ya cerrada. | *"Esta atención ya está cerrada."* |
| Usted sea el médico habilitado y programado. | *"Solo el médico programado con colegiatura y habilitación registrada puede modificar o cerrar la atención."* |
| Tenga texto en **Motivo de Consulta**, **Enfermedad actual / Anamnesis**, **Examen Clínico** y **Plan de Tratamiento**. | *"Complete los datos clínicos: ..."* seguido de la lista de campos faltantes. |
| Los seis **Antecedentes Personales** tengan texto. | *"Documente los antecedentes; indique expresamente cuando no aplica o el paciente no refiere."* |
| Exista triaje para la cita. | *"La atención requiere triaje registrado."* |
| Haya al menos un diagnóstico CIE-10. | *"Registre al menos un diagnóstico CIE-10."* |
| El destino sea válido. | *"Seleccione un destino del paciente válido."* |
| Si el destino es **Alta / Domicilio**, haya **Indicaciones de alta**. | *"Registre las indicaciones de alta."* |
| Cada prestación marcada y el destino Hospitalización o Referencia tengan su documento **generado**. | *"Complete el documento de ... antes del cierre."* (por ejemplo, FARMACIA, LABORATORIO, IMAGEN, INTERCONSULTA, HOSPITALIZACION o REFERENCIA). |
| Tenga un PIN de firma configurado. | *"Configura tu PIN de firma en Mi Perfil antes de continuar."* (con el enlace **Configurar mi PIN**). |
| Haya escrito el PIN. | *"Ingresa tu PIN de firma."* |
| El PIN sea correcto. | *"PIN incorrecto."* |

### Qué pasa después de cerrar

- El estado cambia a **✓ Firmada** y todos los campos quedan bloqueados. Ya no se muestran los botones de guardar ni de cerrar.
- La cita pasa a atendida y sale de la lista de [Registro de atenciones](registro-de-atenciones.md). Sigue disponible en **Ver Historial**.
- El triaje de esa cita ya no se puede corregir.
- No se pueden generar documentos nuevos (receta, órdenes, etc.).
- El sistema guarda una evidencia del cierre: médico responsable, colegiatura, fecha y hora, y un código de verificación (hash) del contenido. En pantalla aparece *"Responsable: <médico> · Colegiatura: <número>"* y la etiqueta **Firmado el <fecha y hora>**.
- Se habilita el botón **Descargar Ficha PDF**.

!!! info "Normativa"
    Tal como indica la pantalla: *"El cierre interno identifica al médico y bloquea la edición. Todavía no incorpora una firma digital con certificado."* La ficha PDF lo declara como *"Firma electrónica simple (Ley N° 27269); no constituye firma digital con certificado."*

## Descargar la Ficha PDF

1. Abra una atención cerrada (desde **Ver Historial**).
2. Haga clic en **Descargar Ficha PDF**. La ficha se abre en una pestaña nueva.

La ficha incluye: motivo de consulta, enfermedad actual, examen clínico, diagnósticos (código, descripción y tipo), plan de tratamiento, indicaciones de alta (si el destino es alta), observaciones (si las hay) y el bloque de firma con la imagen de firma del médico (si la subió en **Mi Perfil**), su nombre, CMP/CEP, fecha y hora de firma y parte del código de verificación.

Si la atención no está cerrada aparece *"La ficha se emite después de firmar la atención"*.

## Configurar el PIN de firma

El PIN se configura una sola vez (y se puede cambiar) en el perfil del usuario:

1. Haga clic en su nombre, en la parte superior derecha, y elija **Mi Perfil**.
2. En el recuadro **Firma electrónica**, verá **PIN de firma** con la etiqueta **Sin configurar** o **Configurado**.
3. Escriba el **PIN (6 dígitos)** (o **Nuevo PIN (6 dígitos)**) y repítalo en **Confirmar PIN**.
4. Escriba su **Contraseña actual (para confirmar el cambio)**.
5. Opcionalmente, suba la **Imagen de tu firma** (PNG, JPG o WebP, hasta 500 KB); se imprimirá en la ficha PDF.
6. Haga clic en **Guardar firma**.

Mensajes del perfil: *"El PIN debe tener exactamente 6 dígitos"*, *"Los PIN no coinciden"*, *"Ingresa tu contraseña actual para confirmar el PIN"*.

!!! note "Nota"
    El recuadro **Firma electrónica** solo aparece si su cuenta está vinculada a una ficha de empleado.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** / **Pendiente de firma** | La atención fue registrada pero no cerrada (borrador). | El médico responsable puede editar, generar órdenes y cerrarla. Aparece en su [Bandeja electronica](bandeja-electronica.md) y en [Firma Electrónica › Bandeja](../firma-electronica/bandeja.md). |
| **Firmada** / **✓ Firmada** | La atención fue cerrada con PIN. | Solo consulta y **Descargar Ficha PDF**. |

## Validaciones y mensajes frecuentes

- *"El motivo de consulta es obligatorio"* — Escriba el **Motivo de Consulta** antes de guardar.
- *"La atención requiere una cita confirmada."* — La cita no está confirmada (o ya fue atendida).
- *"Registre el triaje antes de iniciar la atención médica."* — Falta el triaje de la cita.
- *"Esta cita ya tiene atención médica."* — Ya existe una atención para la cita. Recargue la página para abrirla.
- *"La atención requiere una cuenta médica vinculada al empleado desde SIGARH > Mantenimiento > Usuarios."* — Su cuenta no es una cuenta médica vinculada a un empleado.
- *"No repita un diagnóstico en la misma atención."* — Quite el diagnóstico duplicado.
- *"Seleccione diagnósticos activos del catálogo CIE-10 de este hospital."* — Algún diagnóstico ya no está activo en el catálogo.
- *"No se pudo consultar el catálogo CIE-10. Reintenta la búsqueda."* — Falló la búsqueda; vuelva a escribir.
- *"No puede editar una atención cerrada."* — La atención ya fue firmada.
- *"No se pudo generar la ficha PDF"* — Vuelva a intentarlo.

## Consejos

!!! tip "Consejo"
    Guarde con frecuencia mientras atiende. Antes de pulsar **Cerrar atención**, revise que cada documento de las órdenes muestre la etiqueta **Receta Generada** / **Orden Generada** o el número correspondiente: es el error de cierre más frecuente.
