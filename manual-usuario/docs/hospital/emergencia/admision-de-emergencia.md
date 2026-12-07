# Admisión de emergencia

Permite registrar la llegada de un paciente al servicio de emergencia, abrir su número de cuenta de emergencia y enviarlo a triaje.

**Ruta de menú:** Portal Hospital › Emergencia › Admisión de emergencia
**Permiso necesario:** módulo *Emergencia* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Admisión de Emergencia** y muestra:

- **Botón de cabecera:** **Nueva Admisión**, para registrar una admisión.
- **Indicadores:** **Total Admisiones**, **Admitidos**, **En Triaje** y **Atendidos**.
- **Buscador:** escriba en **Buscar por paciente o cuenta...** el nombre del paciente, el número de cuenta o el número de historia clínica.
- **Filtros rápidos:** **Todos**, **Admitidos**, **En Triaje** y **Atendidos**, cada uno con la cantidad de registros.
- **Tabla de admisiones**, de la más reciente a la más antigua:

| Columna | Qué muestra |
|---|---|
| **Cuenta** | Número de cuenta de emergencia (formato `EMG-año-correlativo`). |
| **HC** | Número de historia clínica del paciente, si tiene. |
| **Paciente** | Nombre completo del paciente. |
| **Servicio** | Servicio de emergencia elegido en la admisión. |
| **Triaje** | **Completado** si ya se registró el triaje; **Pendiente** si aún no. |
| **Estado** | Estado de la admisión (ver [Estados](#estados)). |
| **Acción** | Iconos para continuar con el paciente. |

En la columna **Acción**:

- El icono del portapapeles (**Realizar Triaje**) aparece cuando el triaje está pendiente. Lleva a la pantalla de triaje.
- El icono del corazón (**Iniciar Atención**) aparece cuando el triaje ya se registró. Lleva a la pantalla de atención médica.

Al pie de la tabla se indica cuántas admisiones se muestran y aparece el botón **Limpiar filtros** cuando hay un filtro o búsqueda activa.

## Registrar una admisión de emergencia

1. Haga clic en **Nueva Admisión**. Se abre la pantalla **Registrar Admisión de Emergencia**.
2. En la sección **Paciente**, escriba el DNI del paciente (8 dígitos) en el campo **DNI del paciente...**.
3. Haga clic en **Buscar** o presione Enter.
    - Si el paciente existe, aparece su nombre y DNI. Si se equivocó de paciente, haga clic en **Quitar** y busque de nuevo.
    - Si el paciente no existe, aparece el mensaje **No se encontró el paciente. Regístralo rápido:** (vea [Registrar rápidamente a un paciente nuevo](#registrar-rapidamente-a-un-paciente-nuevo)).
4. En la sección **Datos de la Admisión**, complete los campos de la tabla siguiente.
5. Haga clic en **Registrar Admisión**.
6. El sistema crea la admisión, le asigna un número de cuenta y abre automáticamente la pantalla **Triaje de Emergencia** (vea [Atenciones](atenciones.md#registrar-el-triaje-de-emergencia)).

Para salir sin guardar, haga clic en **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Servicio de Emergencia** | Sí | **Emergencia General** (valor por defecto), **Gineco-Obstetricia**, **Pediatría** o **Traumatología**. |
| **Fuente de Financiamiento** | No | Escriba la fuente (por ejemplo, SIS o Particular). Al escribir, el sistema sugiere los seguros activos registrados en el hospital. |

**Acompañante** (todos los datos son opcionales):

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre y Apellidos** | No | Nombre completo del acompañante. |
| **Documento** | No | Documento de identidad del acompañante. |
| **Parentesco** | No | Relación con el paciente. |
| **Teléfono** | No | Teléfono de contacto. |
| **Dirección** | No | Dirección del acompañante. |

**Observaciones:** campo libre opcional para anotaciones adicionales sobre la admisión.

En el panel lateral, el recuadro **Estado del Formulario** marca con ✓ lo que ya completó (**Paciente**, **Servicio**, **Acompañante**).

## Registrar rápidamente a un paciente nuevo

Si al buscar por DNI el paciente no existe, el sistema muestra un formulario corto para registrarlo sin salir de la admisión.

1. Complete los datos del paciente.
2. Si el paciente no puede ser identificado, marque **No Identificado (NN)**. En ese caso el paciente se registra sin DNI.
3. Haga clic en **Registrar y usar**. El paciente queda seleccionado para la admisión.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Primer Nombre** | Sí | Primer nombre del paciente. |
| **Apellido Paterno** | Sí | Apellido paterno. |
| **Apellido Materno** | No | Apellido materno. |
| **Fecha de Nacimiento** | Sí | Fecha de nacimiento. |
| **Sexo** | Sí | **Masculino** o **Femenino**. |
| **No Identificado (NN)** | No | Marque esta casilla si el paciente llega sin identificación. |

!!! note "Nota"
    Si no marca **No Identificado (NN)**, el paciente se registra con el DNI que escribió en la búsqueda.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Admitido** | Se registró la admisión; falta el triaje. | Realizar el triaje. |
| **En Triaje** | Ya se registró el triaje; falta la atención médica. | Iniciar la atención. |
| **en_atencion** | El médico registró la atención, pero aún no la firma. | Completar y firmar la atención. |
| **Atendido** | La atención fue firmada con destino **Atención Ambulatoria**. | Consultar la atención. |
| **alta** | La atención fue firmada con destino **Alta**. | Consultar la atención. |
| **fallecido** | La atención fue firmada con destino **Fallecido**. | Consultar la atención. |
| **derivado** | La atención fue firmada con destino **Hospitalización**, **Interconsulta** o **Referencia**. | Seguir el caso en la cola correspondiente. |

!!! note "Nota"
    Los filtros rápidos y los indicadores de la cabecera solo cuentan los estados **Admitidos**, **En Triaje** y **Atendidos**. Los demás estados aparecen en la tabla con el nombre que les da el sistema (por ejemplo, **derivado**). Use el filtro **Todos** para verlos.

## Validaciones y mensajes frecuentes

- "Ingresa un DNI válido de 8 dígitos" — el DNI escrito tiene menos de 8 dígitos. Corríjalo y vuelva a buscar.
- "Completa todos los campos requeridos del paciente" — en el registro rápido falta **Primer Nombre**, **Apellido Paterno**, **Fecha de Nacimiento** o **Sexo**.
- "Selecciona un paciente primero" — intentó registrar la admisión sin haber elegido un paciente.
- "El paciente no pertenece a este hospital" — el paciente seleccionado no está registrado en su hospital. Búsquelo nuevamente o regístrelo.
- "Error al registrar la admisión" — no se pudo guardar. Vuelva a intentarlo; si persiste, comuníquese con soporte.

## Consejos

!!! tip "Consejo"
    Verifique los datos del paciente antes de registrar la admisión. Un triaje completo es esencial para una atención oportuna.
