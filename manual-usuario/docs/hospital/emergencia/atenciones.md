# Atenciones

Reúne el seguimiento de cada paciente de emergencia desde la admisión hasta su destino clínico: el triaje, la atención médica, el destino del paciente y la firma de la atención.

**Ruta de menú:** Portal Hospital › Emergencia › Atenciones
**Permiso necesario:** módulo *Emergencia* habilitado en su perfil. Para firmar una atención se necesita además una cuenta de médico (vea [Firmar la atención](#firmar-la-atencion)).

## Vista general de la pantalla

La pantalla se titula **Atenciones de emergencia** (*Seguimiento desde la admisión hasta el destino clínico*) y muestra solo los pacientes que ya tienen una atención médica registrada.

- **Buscador:** escriba en **Paciente o número de cuenta**.
- **Filtro de destino:** **Todos los destinos**, **Atención ambulatoria**, **Hospitalización**, **Referencia**, **Interconsulta**, **Alta** o **Fallecido**.
- **Botón** **Actualizar**, para volver a cargar la lista.

| Columna | Qué muestra |
|---|---|
| **Cuenta** | Número de cuenta de emergencia. |
| **Paciente** | Nombre del paciente. |
| **Prioridad** | Prioridad asignada en el triaje (I, II o III). |
| **Motivo** | Motivo de consulta registrado por el médico. |
| **Destino** | Destino elegido en la atención. |
| **Firma** | **Firmada** o **Borrador**. |
| **Derivación** | Situación del destino: **Pendiente de firma** mientras la atención no está firmada; luego **pendiente** o **completado**. |
| **Acción** | Enlace **Ver**, que abre la atención. |

!!! note "Nota"
    Los pacientes que aún no tienen triaje o atención no aparecen aquí. Para iniciar su triaje o atención, use la tabla de [Admisión de emergencia](admision-de-emergencia.md).

## Registrar el triaje de emergencia

El triaje se abre automáticamente después de registrar la admisión. También puede abrirlo desde **Admisión de emergencia** con el icono del portapapeles (**Realizar Triaje**).

La pantalla **Triaje de Emergencia** muestra en la parte superior el nombre del paciente, su DNI (o **NN**), el número de **Cuenta** y el servicio de emergencia.

1. En **Prioridad**, haga clic en uno de los tres botones:
    - **I – Grave**: atención inmediata (rojo).
    - **II – Urgente**: (ámbar).
    - **III – Leve**: (verde).
2. Registre los signos vitales disponibles (tabla siguiente).
3. Si lo necesita, escriba una **Observación**.
4. Haga clic en **Guardar Triaje**. El botón permanece desactivado hasta que elija una prioridad.
5. El sistema guarda el triaje y abre la pantalla **Atención de Emergencia**.

Para salir sin guardar, haga clic en **Salir**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Prioridad** | Sí | I = grave/inmediata, II = urgente, III = leve. |
| **Pulso (lat/min)** | No | Latidos por minuto. |
| **Frec. Respiratoria (rpm)** | No | Respiraciones por minuto. |
| **Temperatura (°C)** | No | Admite un decimal. |
| **Peso (kg)** | No | Admite un decimal. |
| **Presión Arterial** | No | Dos casillas: sistólica (**Sist**) y diastólica (**Diast**). |
| **Talla (cm)** | No | Admite un decimal. |
| **Frec. Cardiaca (lat/min)** | No | Latidos por minuto. |
| **Saturación O₂ (%)** | No | Porcentaje de saturación de oxígeno. |
| **Observación** | No | Notas adicionales del triaje. |

En el panel lateral, **Resumen del Triaje** muestra la prioridad elegida y los signos vitales principales, y **Estado del Formulario** indica cuántos de los 8 signos vitales completó.

!!! warning "Importante"
    Cada admisión admite un solo triaje. Una vez guardado, no se puede volver a registrar.

## Registrar la atención de emergencia

La pantalla **Atención de Emergencia** se abre al guardar el triaje, o desde **Admisión de emergencia** con el icono del corazón (**Iniciar Atención**), o desde **Atenciones** con el enlace **Ver**.

En la parte superior se ve el paciente, su DNI y la situación de la atención (**Pendiente** o **Firmado**). Debajo aparece el resumen **Triaje — Prioridad** con la prioridad y los signos vitales (**P.A.**, **Temp.**, **SO₂**, **Pulso**, **FC**).

1. En la sección **Registro de Atención**, complete los campos de la tabla siguiente.
2. Para agregar diagnósticos, escriba al menos 2 caracteres del código o la descripción en **Buscar código o descripción...** y haga clic en el diagnóstico de la lista. Para quitarlo, use el botón de quitar junto al diagnóstico.
3. Elija el **Destino** del paciente (vea [Elegir el destino del paciente](#elegir-el-destino-del-paciente)).
4. Haga clic en **Registrar Atención**. Aparece el mensaje "Guardado correctamente". La atención queda como borrador.
5. Puede seguir corrigiendo los datos y guardar con **Guardar Cambios** las veces que necesite, mientras no la firme.

Para regresar a la lista de admisiones, haga clic en **Volver**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Motivo de Consulta** | Sí | Motivo por el que el paciente acude a emergencia. |
| **Examen Clínico** | No | Hallazgos del examen clínico. |
| **Diagnósticos CIE-10** | No | Uno o más diagnósticos del catálogo CIE-10 del hospital. |
| **Plan de Tratamiento** | No | Tratamiento indicado. |
| **Observaciones** | No | Notas adicionales. |
| **Destino** | Sí | Siguiente paso del paciente. Por defecto: **Atención Ambulatoria**. |

!!! note "Nota"
    Los diagnósticos se guardan cuando registra la atención por primera vez. Agregue todos los diagnósticos antes de pulsar **Registrar Atención**.

## Elegir el destino del paciente

El campo **Destino** define qué pasa con el paciente cuando se firma la atención:

| Destino | Qué ocurre al firmar |
|---|---|
| **Atención Ambulatoria** | El caso se cierra. La admisión pasa a **Atendido**. |
| **Alta** | El caso se cierra. La admisión pasa a **alta**. |
| **Fallecido** | El caso se cierra. La admisión pasa a **fallecido**. |
| **Hospitalización** | El paciente entra a la cola [Observación / Hospitalización](observacion-hospitalizacion.md) como **Pendiente**. |
| **Interconsulta** | El paciente entra a la cola [Interconsultas](interconsultas.md) como **Pendiente**. |
| **Referencia** | El paciente entra a la cola [Referencias](referencias.md) como **Pendiente**. |

Después de firmar, el sistema lo lleva automáticamente a la cola del destino elegido (Hospitalización, Interconsulta o Referencia), o a la lista **Atenciones** en los demás casos.

## Firmar la atención

La firma cierra la atención. Solo puede firmar un **médico** cuya cuenta esté vinculada a su ficha de empleado, con profesión de médico, colegiatura registrada y habilitación vigente. Quien firma queda como médico responsable de la atención.

Antes de firmar por primera vez, configure su PIN de firma electrónica (6 dígitos) en **Mi Perfil**.

1. Con la atención ya registrada, haga clic en **Firmar Atención**. El sistema guarda primero los últimos cambios.
2. En la ventana **Confirmar firma**, escriba su **PIN (6 dígitos)**.
3. Haga clic en **Confirmar y firmar** (o presione Enter). Para desistir, haga clic en **Cancelar**.
4. Aparece "Atención firmada correctamente" y el sistema abre la cola del destino elegido.

Una atención firmada muestra la etiqueta **Firmado** y sus campos quedan bloqueados.

!!! info "Normativa"
    La ficha firmada indica: "Firma electrónica simple (Ley N° 27269); no constituye firma digital con certificado."

## Descargar la ficha de atención

Cuando la atención está firmada, aparece el botón **Descargar Ficha PDF**. Al pulsarlo se abre en una nueva pestaña la **FICHA DE ATENCIÓN DE EMERGENCIA**, que incluye:

- Datos del paciente (nombre, DNI, edad, historia clínica), médico y destino.
- Motivo de consulta, examen clínico, diagnósticos, plan de tratamiento y observaciones.
- Bloque de firma: imagen de la firma del médico (si la registró), nombre, número de colegiatura, fecha y hora de firma y un código de verificación.

La ficha solo se emite después de firmar la atención.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Borrador** / **Pendiente** | La atención está registrada pero no firmada. | Editar con **Guardar Cambios** y firmar con **Firmar Atención**. |
| **Firmada** / **Firmado** | La atención fue cerrada con el PIN del médico. | Consultar y **Descargar Ficha PDF**. No se puede editar. |

## Validaciones y mensajes frecuentes

- "Selecciona una prioridad" — debe elegir la prioridad I, II o III antes de guardar el triaje.
- "Esta admisión ya tiene un triaje registrado" — el triaje ya fue guardado; continúe con la atención.
- "El motivo de consulta es requerido" / "El motivo de consulta es requerido para firmar" — complete **Motivo de Consulta**.
- "Esta admisión ya tiene una atención registrada" — la atención ya existe; vuelva a abrirla para editarla.
- "Uno o más diagnósticos no pertenecen a este hospital" — quite el diagnóstico y búsquelo de nuevo en el catálogo.
- "No se puede editar una atención ya firmada" — la atención ya está cerrada.
- "Esta atención ya está firmada" — no es necesario volver a firmar.
- "La atención requiere una cuenta médica vinculada al empleado desde SIGARH > Mantenimiento > Usuarios." — su usuario no es de médico o no está vinculado a su ficha de empleado. Pida al administrador que lo vincule.
- "Solo un médico con colegiatura y habilitación registrada puede firmar la atención." — su ficha de empleado no tiene profesión de médico, número de colegiatura o habilitación registrados. Pida a Recursos Humanos que la actualice.
- "Configura tu PIN de firma en Mi Perfil antes de continuar." — aún no tiene PIN de firma. Use el enlace **Configurar mi PIN** que aparece en la ventana.
- "Ingresa tu PIN de firma." — escriba su PIN.
- "PIN incorrecto." — el PIN no coincide. Vuelva a escribirlo.
- "La ficha se emite después de firmar la atención" — firme la atención antes de descargar la ficha.
