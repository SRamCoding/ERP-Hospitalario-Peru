# Referencias

Muestra la cola de pacientes de emergencia que el médico decidió referir a otro establecimiento de salud al firmar su atención.

**Ruta de menú:** Portal Hospital › Emergencia › Referencias
**Permiso necesario:** módulo *Emergencia* habilitado en su perfil. Para generar la referencia se necesita también el módulo *Referencias*.

## Vista general de la pantalla

La pantalla se titula **Emergencia - Referencias** (*Pacientes derivados a otro establecimiento desde una atención de emergencia firmada*).

| Columna | Qué muestra |
|---|---|
| **Cuenta** | Número de cuenta de emergencia. |
| **Paciente** | Nombre del paciente. |
| **Estado** | **Pendiente** o **Completado**. |
| **Fecha** | Fecha y hora en que se firmó la derivación. |
| **Acción** | **Ver atención** y, si está pendiente, **Admitir en Referencias**. |

Si no hay derivaciones, la tabla muestra **Sin derivaciones**.

## Generar la referencia de un paciente pendiente

La derivación se completa cuando se genera la referencia en el módulo Referencias, donde se indica el establecimiento destino.

1. Ubique al paciente con estado **Pendiente**.
2. Si desea revisar la atención, haga clic en **Ver atención**.
3. Haga clic en **Admitir en Referencias**. El sistema abre **Referencias › Referencias**.
4. Allí, haga clic en **Admitir desde Emergencia**, elija al paciente y complete los datos de la referencia. El detalle está en [Referencias](../referencias/referencias.md#admitir-una-referencia-derivada-de-emergencia).
5. Al generarse la referencia, el paciente pasa a **Completado** en esta cola automáticamente.

!!! note "Nota"
    Cuando hay pacientes pendientes, la pantalla recuerda: "Las pendientes se resuelven admitiéndolas en Referencias — ahí se registra el dato clínico real (cama, especialidad u hospital destino) y la cola se actualiza sola."

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | El médico firmó la derivación y falta generar la referencia. | **Admitir en Referencias**. |
| **Completado** | La referencia ya fue generada. | **Ver atención**. |

## Validaciones y mensajes frecuentes

- "No se pudo cargar la cola" — no se pudo obtener la lista. Recargue la página.
