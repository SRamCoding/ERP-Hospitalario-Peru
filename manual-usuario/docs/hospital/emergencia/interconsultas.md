# Interconsultas

Muestra la cola de pacientes para los que el médico de emergencia solicitó la evaluación de otra especialidad al firmar su atención.

**Ruta de menú:** Portal Hospital › Emergencia › Interconsultas
**Permiso necesario:** módulo *Emergencia* habilitado en su perfil. Para registrar la interconsulta se necesita también el módulo *Hospitalización*.

## Vista general de la pantalla

La pantalla se titula **Interconsultas desde Emergencia** (*Solicitudes derivadas por el médico de emergencia para evaluación de otra especialidad*).

| Columna | Qué muestra |
|---|---|
| **Cuenta** | Número de cuenta de emergencia. |
| **Paciente** | Nombre del paciente. |
| **Estado** | **Pendiente** o **Completado**. |
| **Fecha** | Fecha y hora en que se firmó la derivación. |
| **Acción** | **Ver atención** y, si está pendiente, **Admitir en Interconsultas**. |

Si no hay derivaciones, la tabla muestra **Sin derivaciones**.

## Registrar la interconsulta de un paciente pendiente

La derivación se completa cuando se registra la interconsulta en el módulo de Hospitalización, donde se indica la especialidad.

1. Ubique al paciente con estado **Pendiente**.
2. Si desea revisar la atención, haga clic en **Ver atención**.
3. Haga clic en **Admitir en Interconsultas**. El sistema abre **Hospitalizacion › Interconsultas**.
4. Allí, haga clic en **Admitir Interconsulta desde Emergencia**, elija al paciente y complete la solicitud.
5. Al registrarse la interconsulta, el paciente pasa a **Completado** en esta cola automáticamente.

!!! note "Nota"
    Cuando hay pacientes pendientes, la pantalla recuerda: "Las pendientes se resuelven admitiéndolas en Interconsultas — ahí se registra el dato clínico real (cama, especialidad u hospital destino) y la cola se actualiza sola."

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | El médico firmó la derivación y falta registrar la interconsulta. | **Admitir en Interconsultas**. |
| **Completado** | La interconsulta ya fue registrada. | **Ver atención**. |

## Validaciones y mensajes frecuentes

- "No se pudo cargar la cola" — no se pudo obtener la lista. Recargue la página.
