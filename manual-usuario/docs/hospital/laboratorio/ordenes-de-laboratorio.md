# Ordenes de Laboratorio

Permite registrar órdenes de exámenes de laboratorio para un paciente y consultar todas las órdenes del hospital, incluidas las que llegan desde Consulta Externa.

**Ruta de menú:** Portal Hospital › Laboratorio › Ordenes de Laboratorio
**Permiso necesario:** módulo *Laboratorio* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Laboratorio · Órdenes**. En la cabecera hay tres botones:

- **Actualizar**: vuelve a cargar la lista.
- **Exportar CSV**: descarga en un archivo CSV las órdenes que cumplen los filtros aplicados.
- **Agregar**: abre el formulario **Registrar orden**.

Debajo están las pestañas del módulo (**Órdenes**, **Movimientos**, **Cupos**, **Ficha Covid**).

### Filtros de búsqueda

| Filtro | Descripción |
|---|---|
| **N.° orden** | Número de la orden (o parte de él). |
| **N.° historia clínica** | Número de historia clínica del paciente. |
| **N.° cuenta** | Número de cuenta de la atención. |
| **Apellido paterno** | Apellido paterno del paciente. |
| **Fecha** | Fecha en que se registró la orden. |
| **Estado** | **Todos**, **pendiente**, **en_proceso**, **completada** o **anulada**. |
| **Tipo de servicio** | Casillas: **Consulta externa**, **Apoyo al diagnóstico**, **Hospitalización**, **Emergencia**. Puede marcar varias. |

Pulse **Buscar** para aplicar los filtros o **Limpiar** para quitarlos.

### Tabla de resultados

El título muestra **Órdenes · N registros**. Con **Mostrar** elige ver 10, 20 o 50 filas por página, y con **Anterior** / **Siguiente** cambia de página.

| Columna | Contenido |
|---|---|
| **Número** | Número de la orden (empieza con OL). |
| **N.° cuenta** | Número de cuenta asociado. |
| **HC** | Historia clínica del paciente. |
| **Paciente** | Nombre completo. |
| **Estado** | Estado de la orden. |
| **Fecha** | Fecha y hora de registro. |
| **Ordena prueba** | Médico que solicita. |
| **Servicio** | Servicio de procedencia. |
| **Fuente financ.** | Fuente de financiamiento (SIS, particular, etc.). |
| **Registrado por** | Usuario que registró la orden. |

En **Acciones**, el icono del ojo (Ver) abre el detalle de la orden.

## Registrar una orden nueva

1. Haga clic en **Agregar**. Se abre el panel **Registrar orden**.
2. En **Buscar paciente por DNI, HC o apellidos**, escriba al menos 2 caracteres y pulse **Buscar paciente**.
3. Haga clic sobre el paciente correcto en la lista. Aparece una tarjeta con su nombre, HC, sexo, fecha de nacimiento y teléfono.
4. Complete los datos de la orden:

    | Campo | Obligatorio | Descripción |
    |---|---|---|
    | **Tipo de servicio** | Sí | **Consulta externa**, **Apoyo al diagnóstico** (valor por defecto), **Hospitalización** o **Emergencia**. |
    | **N.° cuenta** | No | Número de cuenta de la atención, si lo tiene. Máximo 50 caracteres. |
    | **Fuente financiamiento** | Sí | Escriba o elija de la lista de seguros del hospital. |
    | **Servicio** | Sí | Servicio que solicita el examen. |
    | **Especialidad** | No | Especialidad; puede dejar **Sin especialidad**. |
    | **Médico orden** | Sí | Médico que ordena los exámenes. |
    | **Indicación clínica** | No | Motivo o datos clínicos relevantes. |

5. Agregue los exámenes:
    1. Si la lista es larga, escriba parte del nombre en **Buscar exámenes** y pulse **Buscar**.
    2. Elija el examen en **Examen** (se muestra código y nombre) y pulse **Agregar**.
    3. Repita para cada examen. Para quitar uno, pulse la **X** a su derecha.
6. Pulse **Guardar orden**. El botón solo se activa si hay un paciente seleccionado y al menos un examen.

Aparece el mensaje "Orden registrada." y el sistema abre directamente el formulario **Agendar / editar laboratorio** con esa orden cargada, para que pueda agendarla en ese momento. Vea [Movimientos](movimientos.md#agendar-una-orden).

!!! note "Nota"
    Si el paciente no aparece, el sistema muestra "No se encontraron pacientes. Regístrelo primero en Gestión de Pacientes." Primero debe registrarse al paciente en Admisión.

## Ver el detalle de una orden

Pulse el icono del ojo en la fila. El panel de detalle muestra:

- Número de orden, paciente y estado.
- HC, cuenta, servicio y médico; la indicación clínica.
- La lista de exámenes con su código, nombre y tipo de muestra.

Botones disponibles:

- **Agendar laboratorio**: aparece solo si la orden está **pendiente** y aún no tiene movimiento. Abre el formulario de agendamiento con la orden cargada.
- **Ver movimiento**: aparece si la orden ya fue agendada. Lleva al detalle del movimiento en [Movimientos](movimientos.md).
- **Cerrar**: oculta el detalle.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **pendiente** | Orden registrada, aún sin agendar. | Agendarla (**Agendar laboratorio**). |
| **en_proceso** | Ya tiene un movimiento agendado o en curso. | Ver el movimiento. |
| **completada** | El informe de resultados fue validado. | Ver el movimiento e imprimir resultados. |
| **anulada** | Su movimiento fue anulado. | Solo consulta. |

La orden cambia de estado automáticamente según lo que ocurre con su movimiento; no se cambia a mano.

## Validaciones y mensajes frecuentes

- "Orden registrada." — La orden se guardó correctamente.
- "No repita exámenes en la orden" — Hay un examen agregado dos veces.
- "Seleccione la admisión de emergencia asociada" — Eligió **Emergencia** como tipo de servicio; las órdenes de emergencia deben originarse desde la admisión de emergencia del paciente. Use otro tipo de servicio o registre la orden desde Emergencia.
- "Registro no encontrado en este hospital" — El paciente, servicio, médico, especialidad o examen elegido no existe o está inactivo.
- "Acote los filtros: el reporte admite hasta 10000 registros" — Al exportar CSV hay demasiados registros; agregue filtros (por ejemplo, una fecha).

## Consejos

!!! tip "Consejo"
    Para ver solo lo que falta agendar, filtre por **Estado** = **pendiente**.
