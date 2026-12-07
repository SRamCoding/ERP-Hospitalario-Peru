# Movimientos

Pantalla de trabajo interno del banco de sangre: registro de donantes, extracción y tamizaje de unidades, fraccionamiento en componentes, inventario y kardex de trazabilidad.

**Ruta de menú:** Portal Hospital › Banco de Sangre › Movimientos
**Permiso necesario:** módulo *Banco de Sangre* habilitado en su perfil.

## Vista general de la pantalla

En la parte superior hay cuatro botones que funcionan como pestañas: **Donantes**, **Unidades**, **Inventario** y **Kardex**. Al abrir la pantalla se muestra **Donantes**.

## Donantes

### Registrar un donante

1. En el bloque **Nuevo donante**, complete:

    | Campo | Obligatorio | Descripción |
    |---|---|---|
    | **DNI** | Sí | No puede repetirse entre donantes del hospital. |
    | **Nombres** | Sí | |
    | **Apellido paterno** | Sí | |
    | **Apellido materno** | Sí | |
    | **Fecha de nacimiento** | Sí | |
    | **Sexo** | Sí | **M** o **F**. |
    | **Celular** | No | |
    | **Correo** | No | |

2. Pulse **Registrar donante**. Aparece "Donante registrado."

### Lista de donantes

Título **N donantes**. Columnas:

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre completo. |
| **DNI** | Documento. |
| **Grupo/Rh** | Se completa con la primera extracción registrada. |
| **Última donación** | Fecha de la última extracción. |
| **Estado** | **Activo** o **Diferido**. Un donante diferido no puede donar. |

## Unidades

### Registrar una extracción

1. Pulse **Unidades**.
2. En **Nueva extracción**, complete:

    | Campo | Obligatorio | Descripción |
    |---|---|---|
    | **Donante** | Sí | Elija de la lista (nombre y DNI). |
    | **Grupo sanguíneo** | Sí | **A**, **B**, **AB** u **O** (por defecto **O**). |
    | **Factor Rh** | Sí | **+** o **-**. |
    | **Peso (kg)** | No | |
    | **Hemoglobina (g/dL)** | No | |
    | **PA sistólica** | No | Presión arterial sistólica. |
    | **PA diastólica** | No | Presión arterial diastólica. |

3. Pulse **Registrar extracción**. Aparece "Extracción registrada. Ahora registre el tamizaje serológico."

La unidad recibe un número (empieza con UNI) y queda en estado **extraida**. El grupo, Rh y la fecha de última donación del donante se actualizan con estos datos.

Si no hay donantes registrados, el botón está desactivado y se muestra "Registre primero un donante en la pestaña Donantes."

### Lista de unidades

Título **N unidades**. Columnas: **N.° unidad**, **Donante**, **Grupo/Rh**, **Tamizaje** (**Registrado** / **Pendiente**), **Apto** (**Apto** / **No apto** / —), **Estado** y una columna de acciones con:

- **Tamizaje**: si el tamizaje está pendiente.
- **Fraccionar**: si la unidad es apta y su estado es **extraida**.

### Registrar el tamizaje serológico

1. En la fila de la unidad, pulse **Tamizaje**. Se abre **Tamizaje serológico — número de unidad**.
2. Marque las casillas de los marcadores que resultaron reactivos:
    - **VIH reactivo**
    - **Hepatitis B (HBsAg) reactivo**
    - **Hepatitis C (Anti-HCV) reactivo**
    - **Sífilis reactivo**
    - **Chagas reactivo**
3. Opcionalmente escriba **Motivo de diferimiento (opcional, aun sin reactivos)** si la unidad no debe usarse por otro criterio clínico.
4. Pulse **Registrar tamizaje**. Aparece "Tamizaje registrado."

Resultado según lo registrado:

| Situación | Resultado |
|---|---|
| Algún marcador reactivo | **No apto**; la unidad pasa a **descartada**. Si no escribió motivo, se registra "Tamizaje serológico reactivo". |
| Ningún reactivo, pero con motivo de diferimiento | **No apto**; la unidad pasa a **descartada** con ese motivo. |
| Ningún reactivo y sin motivo | **Apto**; la unidad sigue **extraida** y puede fraccionarse. |

!!! warning "Importante"
    El tamizaje solo se registra una vez por unidad. Revise las casillas antes de confirmar.

### Fraccionar una unidad

1. En una unidad **Apto** y **extraida**, pulse **Fraccionar**. Se abre **Fraccionar — número de unidad**.
2. Marque los componentes a producir: **PAQUETE GLOBULAR**, **PLASMA FRESCO CONGELADO**, **PLAQUETAS**, **CRIOPRECIPITADO**, **SANGRE TOTAL**.
3. Pulse **Producir componentes** (se activa con al menos una casilla). Aparece "Componentes producidos."

Cada componente recibe un código (empieza con CMP), el grupo y Rh de la unidad, estado **disponible** y una fecha de vencimiento calculada desde hoy:

| Componente | Vida útil |
|---|---|
| PAQUETE GLOBULAR | 35 días |
| SANGRE TOTAL | 35 días |
| PLASMA FRESCO CONGELADO | 365 días |
| CRIOPRECIPITADO | 365 días |
| PLAQUETAS | 5 días |

La unidad pasa a **fraccionada** y ya no puede volver a fraccionarse.

### Estados de la unidad

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **extraida** | Sangre extraída. | **Tamizaje**; si es apta, **Fraccionar**. |
| **descartada** | No apta por tamizaje reactivo o diferimiento. | Solo consulta. |
| **fraccionada** | Ya se produjeron sus componentes. | Solo consulta. |

## Inventario

Al pulsar **Inventario** se ven:

- **Tarjetas de resumen**: una por cada combinación de tipo de componente y grupo/Rh, con el número de unidades **disponibles**. Si no hay ninguna: "Sin componentes disponibles en inventario."
- **Tabla de componentes** (título **N componentes**), ordenada por fecha de vencimiento:

| Columna | Contenido |
|---|---|
| **Código** | Código del componente. |
| **Tipo** | Tipo de hemocomponente. |
| **Grupo/Rh** | Grupo y factor. |
| **Vencimiento** | Fecha de vencimiento. |
| **Días** | Días que faltan para vencer. Se resalta cuando faltan 5 días o menos. |
| **Estado** | **disponible**, **reservado**, **transfundido** o **vencido**. |

!!! note "Nota"
    Cada vez que se consulta el inventario, el sistema marca automáticamente como **vencido** todo componente disponible cuya fecha de vencimiento ya pasó, y lo registra en el kardex. Un componente vencido nunca aparece como disponible para asignar.

### Estados del componente

| Estado | Significado |
|---|---|
| **disponible** | Listo para asignarse a una solicitud. |
| **reservado** | Asignado a una solicitud transfusional. |
| **transfundido** | Dispensado al paciente. |
| **vencido** | Superó su fecha de vencimiento. |

## Kardex

Al pulsar **Kardex** se muestra el registro de todos los movimientos de componentes (título **N movimientos**), del más reciente al más antiguo.

| Columna | Contenido |
|---|---|
| **Fecha** | Fecha y hora del movimiento. |
| **Tipo** | Tipo de movimiento (ver tabla siguiente). |
| **Componente** | Código y tipo del componente. |
| **Observaciones** | Detalle, por ejemplo "Fraccionado de UNI-..." o "Prueba cruzada incompatible". |
| **Registrado por** | Usuario que realizó la acción, o "sistema" para los vencimientos automáticos. |

Tipos de movimiento:

| Tipo | Cuándo se registra |
|---|---|
| **ingreso fraccionamiento** | Al producir el componente desde una unidad. |
| **reserva** | Al asignar el componente a una solicitud. |
| **liberacion reserva** | Al volver a disponible por prueba cruzada incompatible o por anulación de la solicitud. |
| **salida transfusion** | Al dispensar el componente. |
| **vencimiento** | Al detectarse que el componente venció. |

Con el kardex se puede seguir cada componente desde su unidad de origen (y por ella, el donante) hasta la solicitud y el paciente al que se dispensó.

## Validaciones y mensajes frecuentes

- "Ya existe un donante registrado con ese DNI" — El donante ya existe; búsquelo en la lista.
- "Donante no encontrado" — Vuelva a cargar la pestaña y elija el donante otra vez.
- "El donante está diferido permanentemente" — Un donante **Diferido** no puede registrar extracciones.
- "Esta unidad ya tiene tamizaje registrado" — El tamizaje solo se registra una vez.
- "Solo se pueden fraccionar unidades aptas (tamizaje no reactivo)" — La unidad no es apta o falta el tamizaje.
- "La unidad ya está en estado '...'" — La unidad ya fue fraccionada o descartada.
- "Debe indicar al menos un tipo de componente a producir" — Marque al menos una casilla.
