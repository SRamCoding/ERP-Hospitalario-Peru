# Servicio Social

El módulo **Servicio Social** registra la evaluación social de los pacientes (vivienda, situación socioeconómica, red de apoyo y factores de riesgo), las gestiones que realiza el trabajador social y la derivación a entidades externas, hasta el cierre del caso.

**Ruta de menú:** Portal Hospital › Servicio Social › Servicio Social
**Permiso necesario:** módulo *Servicio Social* habilitado en su perfil.

## Quién lo usa

- **Trabajadores sociales** del hospital, que abren la ficha social, registran gestiones y cierran el caso.
- Personal que necesite consultar la situación social de un paciente.

## Flujo típico de trabajo

```mermaid
stateDiagram-v2
    [*] --> abierto: Registrar evaluación
    abierto --> abierto: Registrar gestión
    abierto --> cerrado: Cerrar caso
    cerrado --> [*]
```

1. El trabajador social registra una **Nueva evaluación** del paciente. El sistema genera el número de ficha y deja el caso **abierto**.
2. Mientras el caso está abierto, registra cada gestión realizada (visitas, llamadas, coordinaciones, etc.).
3. Cuando el caso se resuelve, pulsa **Cerrar caso**.

## Vista general de la pantalla

- **Cabecera:** título **Servicio Social** y botón **Nueva evaluación**.
- **Filtros:** botones **Todos**, **abierto** y **cerrado**.
- **Lista de casos** (tarjetas), de los más recientes a los más antiguos. Cada tarjeta muestra:
    - Número de ficha, nombre y DNI del paciente.
    - Origen (Consulta Externa, Emergencia, Hospitalización o Directo), trabajador social y fecha de evaluación.
    - Etiqueta de estado (**abierto** o **cerrado**).
    - **Vivienda**, **Clasificación**, **Factores de riesgo**, **Derivado a** y **Recomendaciones**, cuando se registraron.
    - Tabla de gestiones: **Fecha**, **Tipo**, **Descripción** y **Por** (usuario que la registró).
    - Si el caso está abierto: los controles para registrar una gestión y el botón **Cerrar caso**.

## Registrar una evaluación social

1. Haga clic en **Nueva evaluación**. Se abre el panel **Nueva evaluación social**.
2. Complete los campos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **ID del paciente** | Sí | Identificador interno del paciente en el sistema. |
| **ID del trabajador social** | Sí | Identificador interno del empleado. Debe tener registrada la profesión Trabajador Social (TSO). |
| **Origen (opcional)** | No | **Directo**, **Consulta Externa**, **Emergencia** u **Hospitalización**. |
| **ID del origen** | No | Aparece si eligió un origen distinto de Directo: identificador de la atención u hospitalización. |
| **Tipo de vivienda** | No | PROPIA, ALQUILADA, ALOJADA, ASENTAMIENTO HUMANO o SIN VIVIENDA. |
| **Clasificación socioeconómica (referencial)** | No | NO POBRE, POBRE o POBRE EXTREMO. |
| **Red de apoyo familiar** | No | Texto libre. |
| **Factores de riesgo social** | No | Casillas: violencia familiar, abandono, situacion calle, adulto mayor solo, discapacidad sin soporte, menor en riesgo. Puede marcar varias. |
| **Requiere derivación externa** | No | Casilla. Si la marca, aparece **Entidad de derivación**. |
| **Entidad de derivación** | Sí, si marcó derivación | MIMP, CEM, INABIF, DEMUNA u OTRO. |
| **Recomendaciones** | No | Texto libre. |

3. Haga clic en **Registrar evaluación**. Verá "Evaluación social registrada.".

La fecha de evaluación es la fecha del día en que se registra.

!!! warning "Importante"
    En esta versión, el paciente, el trabajador social y el origen se ingresan mediante su identificador interno del sistema, no con un buscador. Solicite ese dato a su administrador o al área que lo gestiona.

## Registrar una gestión

Solo en casos **abiertos**.

1. En la tarjeta del caso, elija el tipo de gestión: VISITA DOMICILIARIA, LLAMADA TELEFONICA, COORDINACION INTERINSTITUCIONAL, ENTREVISTA, GESTION APOYO SOCIAL u OTRO.
2. Escriba la **Descripción de la gestión**.
3. Haga clic en **Registrar gestión** (se activa cuando hay descripción). Verá "Gestión registrada.".

La gestión queda con la fecha y hora del registro y el nombre del usuario.

## Cerrar un caso

1. En la tarjeta del caso abierto, haga clic en **Cerrar caso**.
2. Confirme en la ventana "¿Cerrar el caso …?" con **Sí, continuar**.
3. Verá "Caso cerrado.". Ya no se podrán registrar gestiones.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **abierto** | Caso en seguimiento. | Registrar gestiones, cerrar caso. |
| **cerrado** | Caso concluido; se guarda la fecha de cierre. | Solo consulta. |

## Validaciones y mensajes frecuentes

- "El profesional debe tener profesión Trabajador Social (TSO) registrada" — el empleado indicado no figura como trabajador social en Recursos Humanos.
- "Paciente no encontrado" — revise el identificador del paciente.
- "Indique como máximo un origen clínico".
- "Indique la entidad de derivación (MIMP, CEM, INABIF, DEMUNA u OTRO)" — marcó derivación externa sin elegir entidad.
- "Este caso ya está cerrado" / "No se pueden registrar gestiones en un caso cerrado".
