# Epidemiologia

El módulo **Epidemiologia** registra las fichas de notificación obligatoria de enfermedades y daños bajo vigilancia (Covid, Cáncer, Diabetes, Dengue y Leptospirosis) y controla su envío a la Red de Salud.

**Ruta de menú:** Portal Hospital › Epidemiologia
**Permiso necesario:** módulo *Epidemiologia* habilitado en su perfil.

## Quién lo usa

- **Personal de la Unidad de Epidemiología**, que registra y controla las fichas.
- El **médico notificante** de cada ficha debe ser un médico con colegiatura y habilitación registradas en Recursos Humanos.

!!! info "Normativa"
    Las pantallas se identifican como "EPIDEMIOLOGÍA · NOTIFICACIÓN OBLIGATORIA (RENACE / CDC-MINSA)". El sistema registra la ficha y su estado de envío localmente; **no** transmite la información a RENACE. El envío se hace por los canales oficiales y luego se marca aquí.

## Submódulos

| Opción de menú | Ficha |
|---|---|
| [Ficha Covid](ficha-covid.md) | COVID-19 |
| [Ficha Cancer](ficha-cancer.md) | Cáncer |
| [Ficha Diabetes](ficha-diabetes.md) | Diabetes |
| [Ficha Dengue](ficha-dengue.md) | Dengue |
| [Ficha Leptospirosis](ficha-leptospirosis.md) | Leptospirosis |

Las cinco pantallas funcionan igual; solo cambian los **datos clínicos** de cada enfermedad. El funcionamiento común se describe a continuación.

## Flujo típico de trabajo

1. Abra la ficha que corresponda y haga clic en **Nueva ficha**.
2. Complete los datos generales y los datos clínicos, y haga clic en **Registrar ficha**.
3. Una vez enviada la ficha a la Red de Salud, haga clic en **Marcar enviado**.

## Vista general de las pantallas

- **Cabecera:** título de la ficha (por ejemplo **Ficha Dengue**) y botón **Nueva ficha**.
- **Filtros:** **Todas**, **registrada**, **enviada_red_salud**.
- **Tabla** (con el total de fichas), de las más recientes a las más antiguas:

| Columna | Contenido |
|---|---|
| **N.° ficha** | Número generado por el sistema; empieza con el tipo de ficha (COVID, DENGUE, etc.). |
| **Paciente** | Nombre y DNI. |
| **Origen** | Consulta Externa, Emergencia o Directo. |
| **Fecha notificación** | Fecha en que se registró la ficha. |
| **Médico notificante** | Médico responsable de la notificación. |
| **Envío** | registrada o enviada_red_salud. |
| (acciones) | **Marcar enviado** y **Ver**. |

## Registrar una ficha

1. Haga clic en **Nueva ficha**. Se abre el panel **Notificar** (nombre de la ficha).
2. Complete los datos generales:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Origen** | Sí | **Consulta Externa** (por defecto), **Emergencia** o **Directo (sin origen clínico registrado)**. |
| **ID del origen** | Sí, si el origen es Consulta Externa o Emergencia | Identificador interno de la atención. El paciente se toma de esa atención. |
| **ID del paciente** | Sí, si el origen es Directo | Identificador interno del paciente. |
| **ID del médico notificante** | Sí | Identificador interno del médico. Debe tener profesión Médico, colegiatura y habilitación registradas. |
| **ID de diagnóstico CIE-10 (opcional)** | No | Identificador del diagnóstico en el catálogo del hospital. |

3. Complete la sección **Datos clínicos** de la enfermedad (vea la página de cada ficha).
4. Escriba **Observaciones** si lo necesita.
5. Haga clic en **Registrar ficha**. Verá "Ficha registrada.".

La fecha de notificación es la fecha del día del registro.

!!! warning "Importante"
    En esta versión, el origen, el paciente, el médico y el diagnóstico se ingresan mediante su identificador interno del sistema, no con un buscador.

## Ver los datos clínicos de una ficha

Haga clic en **Ver** en la fila. Debajo de la tabla se abre el panel **Ficha** (número) con los datos clínicos registrados. Haga clic en **Cerrar** para ocultarlo.

## Marcar una ficha como enviada

1. Haga clic en **Marcar enviado** en la fila.
2. Verá "Ficha marcada como enviada a la Red de Salud.". El estado cambia a **enviada_red_salud** y el botón desaparece.

## Estados de envío

| Estado | Significado |
|---|---|
| **registrada** | Ficha registrada, pendiente de envío. |
| **enviada_red_salud** | Marcada como enviada a la Red de Salud; se guarda la fecha de envío. |

## Validaciones y mensajes frecuentes

- "El médico notificante debe tener colegiatura y habilitación registrada" — el empleado no es médico o le falta colegiatura o habilitación en Recursos Humanos.
- "Ya existe una ficha … para esta atención" — solo se permite una ficha de cada tipo por atención.
- "Atención médica no encontrada" / "Atención de emergencia no encontrada" / "Paciente no encontrado" — revise el identificador.
- "Diagnóstico CIE-10 no encontrado".
- "datos_clinicos inválido para ficha …" — falta un dato clínico obligatorio o tiene formato incorrecto (por ejemplo, una fecha obligatoria vacía).
- "Esta ficha ya fue marcada como enviada".
