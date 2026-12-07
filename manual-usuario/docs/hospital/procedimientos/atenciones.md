# Atenciones

Permite programar procedimientos para un paciente, confirmar el consentimiento informado, registrar los hallazgos al realizarlos o cancelarlos.

**Ruta de menú:** Portal Hospital › Procedimientos › Atenciones
**Permiso necesario:** módulo *Procedimientos* habilitado en su perfil.

## Vista general de la pantalla

- **Cabecera:** título **Atenciones de procedimientos**, con el texto "Programa, documenta y completa procedimientos con consentimiento informado." y el botón **Actualizar**.
- **Programar procedimiento:** formulario de registro.
- **Tabla** de atenciones, de la fecha más reciente a la más antigua:

| Columna | Contenido |
|---|---|
| **Número** | Número de atención generado por el sistema. |
| **Paciente** | Nombre del paciente. |
| **Procedimiento** | Nombre del procedimiento. |
| **Ejecutor** | Profesional que lo realiza. |
| **Fecha** | Fecha y hora programadas. |
| **Estado** | programado, realizado o cancelado. |
| **Acciones** | **Consentimiento**, **Realizar** y **Cancelar**, según el estado. |

## Programar un procedimiento

1. Complete el formulario **Programar procedimiento**:

| Campo | Obligatorio | Descripción |
|---|---|---|
| Paciente (**Seleccione paciente**) | Sí | Nombre y documento del paciente. |
| Procedimiento (**Seleccione procedimiento**) | Sí | Código y nombre del procedimiento. |
| Profesional (**Seleccione profesional habilitado**) | Sí | Solo aparecen los empleados habilitados para el procedimiento elegido en [Asignaciones](asignaciones.md). Se vacía cada vez que cambia el procedimiento. |
| Fecha y hora | No | Si la deja vacía, se registra la fecha y hora actuales. |
| **Consentimiento informado registrado** | No | Marque la casilla si el paciente ya firmó el consentimiento. |

2. Haga clic en **Programar**. El botón se activa cuando paciente, procedimiento y profesional están elegidos.
3. Verá "Procedimiento programado." y la atención aparecerá en la tabla con estado **programado**.

!!! tip "Consejo"
    Si la lista de profesionales está vacía, nadie está habilitado para ese procedimiento. Pida que lo asignen en **Asignaciones**.

## Confirmar el consentimiento informado

Si al programar no marcó la casilla, la fila muestra el botón **Consentimiento**.

1. Haga clic en **Consentimiento**.
2. Verá "Consentimiento registrado." y el botón desaparece.

## Realizar el procedimiento

1. Haga clic en **Realizar** en la fila de la atención programada.
2. En la ventana **Ingrese la información**, escriba los hallazgos del procedimiento ("Registre los hallazgos del procedimiento:").
3. Haga clic en **Aceptar**. Verá "Procedimiento realizado." y el estado cambia a **realizado**.

Si deja los hallazgos en blanco o pulsa **Cancelar** en la ventana, no se registra nada.

!!! warning "Importante"
    No se puede realizar un procedimiento sin consentimiento informado. Confírmelo primero con el botón **Consentimiento**.

## Cancelar un procedimiento

1. Haga clic en **Cancelar** en la fila.
2. Escriba el motivo ("Indique el motivo de cancelación:") y haga clic en **Aceptar**.
3. Verá "Procedimiento cancelado." y el estado cambia a **cancelado**.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **programado** | Pendiente de ejecución. | **Consentimiento** (si falta), **Realizar**, **Cancelar**. |
| **realizado** | Ejecutado; tiene hallazgos registrados. | Solo consulta. |
| **cancelado** | No se realizará; tiene motivo registrado. | Solo consulta. |

## Validaciones y mensajes frecuentes

- "No se puede realizar el procedimiento sin consentimiento informado (Ley N.° 26842, art. 4)" — confirme el consentimiento y vuelva a pulsar **Realizar**.
- "El empleado no está habilitado para realizar este procedimiento" — la habilitación fue retirada; elija otro profesional.
- "La atención está en estado '…'" — la atención ya fue realizada o cancelada por otro usuario; pulse **Actualizar**.
- "Paciente no encontrado" / "Procedimiento no encontrado en el catálogo".
