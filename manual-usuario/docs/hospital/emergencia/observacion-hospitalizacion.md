# Observación / Hospitalización

Muestra la cola de pacientes que el médico de emergencia derivó a hospitalización al firmar su atención.

**Ruta de menú:** Portal Hospital › Emergencia › Observación / Hospitalización
**Permiso necesario:** módulo *Emergencia* habilitado en su perfil. Para admitir al paciente se necesita también el módulo *Hospitalización*.

## Vista general de la pantalla

La pantalla se titula **Emergencia - Observación / Hospitalización** (*Pacientes derivados a hospitalización desde una atención de emergencia firmada*).

| Columna | Qué muestra |
|---|---|
| **Cuenta** | Número de cuenta de emergencia. |
| **Paciente** | Nombre del paciente. |
| **Estado** | **Pendiente** o **Completado**. |
| **Fecha** | Fecha y hora en que se firmó la derivación. |
| **Acción** | **Ver atención** y, si está pendiente, **Admitir en Hospitalización**. |

Si no hay derivaciones, la tabla muestra **Sin derivaciones**.

## Admitir a un paciente pendiente

Esta cola no resuelve la derivación por sí misma: el paciente se completa cuando se le admite en el módulo de Hospitalización, donde se registra la cama.

1. Ubique al paciente con estado **Pendiente**.
2. Si desea revisar la atención, haga clic en **Ver atención**.
3. Haga clic en **Admitir en Hospitalización**. El sistema abre **Hospitalizacion › Hospitalizaciones**.
4. Allí, haga clic en **Admitir desde Emergencia**, elija al paciente y complete la admisión hospitalaria.
5. Al registrarse la hospitalización, el paciente pasa a **Completado** en esta cola automáticamente.

!!! note "Nota"
    Cuando hay pacientes pendientes, la pantalla recuerda: "Las pendientes se resuelven admitiéndolas en Hospitalización — ahí se registra el dato clínico real (cama, especialidad u hospital destino) y la cola se actualiza sola."

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | El médico firmó la derivación y el paciente espera ser admitido. | **Admitir en Hospitalización**. |
| **Completado** | El paciente ya fue admitido en Hospitalización. | **Ver atención**. |

## Validaciones y mensajes frecuentes

- "No se pudo cargar la cola" — no se pudo obtener la lista. Recargue la página.
- "Los destinos de tipo HOSPITALIZACION se resuelven admitiéndolos en su módulo correspondiente (Hospitalización, Interconsultas o Referencias), no aquí." — la derivación debe completarse desde el módulo de Hospitalización.
