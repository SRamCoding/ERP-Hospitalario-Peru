# Programacion Medica

En esta pantalla se consultan las jornadas de atención de los médicos de Consulta Externa: qué médico atiende, en qué especialidad y servicio, qué día, en qué turno y en qué horario. Estas jornadas son la base de los cupos que se usan en [Agendamiento](agendamiento.md).

**Ruta de menú:** Portal Hospital › Admisión › Programacion Medica
**Permiso necesario:** módulo *Admisión* o *Consulta Externa* habilitado en su perfil.

!!! info "Origen de las programaciones"
    Como indica el aviso de la pantalla: *Las jornadas se generan desde los roles aprobados en SIGARH. Los médicos, guardias, horarios y días se validan allí.* En Admisión la programación médica es de **solo consulta**: no se crean ni se editan jornadas desde aquí. Si un horario está mal, debe corregirse en el rol del médico en SIGARH.

## Vista general de la pantalla

La pantalla se titula **Programación Médica** (subtítulo *Consulta Externa · Gestión de citas médicas*).

**Indicadores:**

| Indicador | Qué cuenta |
|---|---|
| **Programaciones del período** | Total de programaciones encontradas con los filtros. |
| **Activas** | Programaciones en estado activo. |
| **Inactivas** | Programaciones que ya no están vigentes. |
| **Especialidades** | Número de especialidades distintas en los resultados. |

**Filtros:**

| Filtro | Descripción |
|---|---|
| **Periodo** | Año (desde dos años antes hasta dos años después del actual) y mes. Por defecto: año actual y **Todos los meses**. |
| **Servicio** | **Todos** o un servicio. |
| **Especialidad** | **Todas** o una especialidad. |
| **Estado** | **Todos**, **Activa** o **Inactiva**. |
| **Código** | Número de la programación (acepta parte del código). Se busca automáticamente mientras escribe. |

El botón **Limpiar** vuelve a los valores por defecto. Junto a los filtros se ve el número de resultados. Los resultados se actualizan apenas cambia un filtro.

!!! note "Nota"
    Cada vez que consulta un periodo, el sistema actualiza automáticamente las programaciones de ese mes con los roles aprobados en SIGARH. Si un rol se aprobó hace poco, basta con volver a consultar el mes para ver sus jornadas.

**Tabla Programaciones Registradas:**

| Columna | Qué muestra |
|---|---|
| **Código** | Número de la programación. |
| **Médico** | Nombre del médico, con sus iniciales. |
| **Especialidad** | Especialidad (o *Sin especialidad*). |
| **Servicio** | Servicio al que pertenece. |
| **Fecha** | Día de la jornada. |
| **Turno** | **MAÑANA**, **TARDE** o **NOCHE**, con un icono (sol, nube o luna). |
| **Hora** | Hora de inicio y de fin. |
| **Modalidad** | **Presencial** o **Virtual**. |
| **Origen** | **Rol SIGARH** (generada desde un rol aprobado) o **Manual**. |
| **Estado** | **Activa** o **Inactiva**. |
| **Acciones** | Icono del ojo (**Ver detalle**). |

Si no hay resultados verá *No hay programaciones para (mes) (año) con estos filtros*, con la sugerencia de elegir otro mes o usar **Todos los meses**. Las agendas aparecen cuando se aprueba un rol de Consulta Externa en SIGARH.

## Consultar una programación

1. Busque la programación con los filtros.
2. Pulse el icono del ojo (**Ver detalle**).
3. Se abre la pantalla **Ver Programación**. El título muestra el médico y, debajo, la especialidad y el estado.
4. Revise los datos. Todos los campos aparecen bloqueados porque la información se sincroniza desde el rol aprobado de SIGARH.
5. Pulse **Volver** para regresar a la lista.

Datos que muestra el detalle:

| Dato | Descripción |
|---|---|
| **Especialidad** y **Médico** | No se pueden modificar. |
| **Fecha** | Día de la jornada. |
| **Turno** | Mañana, Tarde o Noche. |
| **Hora de Inicio** / **Hora de Fin** | Horario de atención. |
| **Tiempo Promedio de Atención (min)** | Duración estimada por paciente. Con este valor se calculan los cupos (por defecto, 15 minutos). |
| **Estado** | Estado de la programación. |
| **Mostrar en Consultorio** | Si la programación es visible en el módulo de consultorio. |
| **Descripción** | Texto descriptivo, si existe. |

A la derecha se muestran los paneles **Información**, **Resumen**, **Consejo** y **Estado**.

## Cómo influye la programación en los cupos

- Los cupos de [Agendamiento](agendamiento.md) se calculan dividiendo el horario (**Hora de Inicio** a **Hora de Fin**) entre el **Tiempo Promedio de Atención**.
- Solo las programaciones **Activas** ofrecen cupos para citar.
- Si un rol de SIGARH deja de estar aprobado o cambia sus días, la programación pasa a **Inactiva** y deja de ofrecer cupos. Las citas que ya estaban separadas **no se cancelan**: quedan marcadas con la alerta **Requiere reprogramar** en [Citados](citados.md).
- Si la jornada vuelve a estar vigente, la alerta desaparece de esas citas.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Activa** | Jornada vigente según el rol aprobado. | Citar pacientes en sus cupos y reprogramar citas hacia ella. |
| **Inactiva** | La jornada ya no está respaldada por un rol aprobado. | Solo consultar. Reprogramar sus citas pendientes a otra programación activa. |

## Validaciones y mensajes frecuentes

- "Error al cargar programaciones" — No se pudo consultar la lista. Vuelva a intentarlo o cambie el periodo.
- "Error al cargar catálogos" — No se cargaron los servicios o especialidades de los filtros. Recargue la página.
- "Error al cargar la programación" — No se pudo abrir el detalle.
- "El mes debe estar entre 1 y 12" — Periodo no válido al sincronizar con SIGARH.

## Consejos

- Si un médico no aparece en la programación de un mes, verifique en SIGARH que su rol de Consulta Externa esté aprobado.
- Para agendar, no necesita pasar por esta pantalla: [Agendamiento](agendamiento.md) muestra directamente las programaciones de la fecha elegida.
