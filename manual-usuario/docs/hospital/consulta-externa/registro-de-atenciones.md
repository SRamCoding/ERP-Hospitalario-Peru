# Registro de atenciones

Punto de partida del médico: muestra los pacientes con cita confirmada que esperan atención y da acceso al historial de atenciones ya registradas.

**Ruta de menú:** Portal Hospital › Consulta Externa › Registro de atenciones
**Permiso necesario:** módulo *Consulta Externa* habilitado en su perfil. Para registrar o cerrar una atención se necesita además ser el médico programado (ver [Atención médica](atencion-medica.md#quien-puede-registrar-y-cerrar-la-atencion)).

## Vista general de la pantalla

La pantalla se titula **Atenciones Médicas** (*Consulta Externa · Gestión de atenciones médicas*). En la cabecera están los botones **Refrescar** y **Ver Historial**.

Indicadores:

| Indicador | Qué cuenta |
|---|---|
| **Total Citas** | Citas confirmadas de la fecha y especialidad elegidas. |
| **Pendientes de Atención** | Las mismas citas: todas esperan que su atención sea cerrada. |
| **Con Triaje** | Citas que ya pasaron por triaje. |
| **Sin Triaje** | Citas que aún no tienen triaje. |

En **Filtros** puede elegir **Fecha** (por defecto, hoy) y **Especialidad** (o **Todas**).

La tabla **Citas para Atención** tiene las columnas **HC**, **Paciente**, **Especialidad**, **Médico**, **Hora**, **Triaje** (**Completado** o **Pendiente**) y **Acción**.

!!! note "Nota"
    Una cita sigue en esta lista mientras su atención no esté cerrada, aunque el médico ya haya empezado a registrarla. Cuando el médico cierra la atención, la cita pasa a atendida y sale de la lista.

## Atender a un paciente

1. Elija la **Fecha** y, si lo desea, la **Especialidad**.
2. Verifique que la columna **Triaje** diga **Completado**. Si dice **Pendiente**, el triaje debe registrarse primero en [Registro de Triaje](registro-de-triaje.md).
3. Haga clic en el icono de la acción (**Atender paciente**).
4. Se abre la pantalla de la atención. Continúe en [Atención médica](atencion-medica.md).

## Consultar el historial de atenciones

1. Haga clic en **Ver Historial**.
2. Se abre **Historial de Atenciones** (*Consulta Externa · Historial de atenciones médicas*).
3. Use los filtros **Fecha**, **DNI Paciente** (escriba y pulse Enter) y **Especialidad**.
4. Para abrir una atención, haga clic en el icono de la acción (**Ver / Editar atención**). Si la atención aún no está cerrada, el médico responsable podrá seguir editándola; si está cerrada, solo se puede consultar y descargar su ficha.

Indicadores del historial: **Total Atenciones**, **Firmadas**, **Pendientes** y **Especialidades**.

Columnas de la tabla **Historial de Atenciones**:

| Columna | Contenido |
|---|---|
| **Fecha / Hora** | Fecha de la programación y hora de la cita. |
| **Paciente** | Nombre del paciente. |
| **DNI** | Documento (muestra **NN** si no tiene). |
| **Especialidad** | Especialidad o servicio. |
| **Médico** | Médico programado. |
| **Destino** | Destino del paciente (**Alta / Domicilio**, **Hospitalización** o **Referencia**) y, a continuación, las prestaciones solicitadas (**Farmacia**, **Laboratorio**, **Imágenes**, **Interconsulta**). |
| **Estado** | **Firmada** o **Pendiente**. |
| **Acción** | Abrir la atención. |

Si no hay resultados aparece *"No hay atenciones registradas"* con el botón **Limpiar filtros**.

!!! info "Nota"
    El historial muestra como máximo las 200 atenciones más recientes que cumplan los filtros. Use los filtros para acotar la búsqueda.

## Validaciones y mensajes frecuentes

- *"No hay citas pendientes"* — No hay citas confirmadas para la fecha y especialidad elegidas.
- *"Error al cargar citas"* / *"Error al cargar el historial"* / *"Error al cargar catálogos"* — Problema de comunicación. Pulse **Refrescar**.
