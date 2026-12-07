# Formato FUA

Permite generar el Formato Único de Atención (FUA) de las atenciones financiadas por el SIS, descargarlo en PDF y registrar su avance: enviado, observado, pagado o anulado.

**Ruta de menú:** Portal Hospital › SIS › Formato FUA
**Permiso necesario:** módulo *SIS* habilitado en su perfil.

## Vista general de la pantalla

La pantalla tiene tres partes:

1. **Atenciones SIS pendientes de generar FUA** (solo aparece si hay pendientes). Muestra la cantidad y, por cada atención, el nombre del paciente, su DNI, el origen (**Consulta Externa** o **Emergencia**), el seguro y la fecha de atención, con el botón **Generar FUA**.
2. **Filtros**: **Paciente, DNI o N.° FUA**, **Estado** (**Todos**, **Generado**, **Enviado**, **Observado**, **Pagado**, **Anulado**) y el botón **Buscar**.
3. **Tabla de FUA** (título ***n* FUA**, 20 por página):

| Columna | Contenido |
|---|---|
| **N.° FUA** | Número del FUA generado por el sistema. |
| **Paciente** | Nombre del paciente. |
| **Seguro** | Seguro que financia la atención. |
| **Fecha atención** | Fecha y hora de la atención. |
| **Estado** | Estado actual del FUA. |
| (sin título) | Icono del ojo (Ver detalle). |

Use **Anterior** y **Siguiente** para cambiar de página.

## Qué atenciones aparecen como pendientes

Una atención aparece en **Atenciones SIS pendientes de generar FUA** cuando cumple todo lo siguiente:

- Es una atención de consulta externa o de emergencia en estado **firmado**.
- La fuente de financiamiento de la cita o de la admisión de emergencia coincide con el nombre de un seguro configurado que exige FUA (el SIS).
- Todavía no tiene un FUA generado.

## Generar un FUA

1. En **Atenciones SIS pendientes de generar FUA**, ubique la atención.
2. Haga clic en **Generar FUA**.

Aparece el mensaje "FUA generado correctamente.", la atención sale de la lista de pendientes y el nuevo FUA aparece en la tabla con estado **generado**.

## Buscar un FUA

1. Escriba el nombre del paciente, su DNI o el número de FUA en **Paciente, DNI o N.° FUA**.
2. Si lo desea, elija un **Estado**.
3. Haga clic en **Buscar**.

## Ver el detalle y descargar el PDF

1. Haga clic en el icono del ojo de la fila.
2. Debajo de la tabla aparece el detalle con:
    - El número de FUA, el paciente, su historia clínica (**HC**), el seguro y el estado.
    - **Origen**, **Cuenta** y **Profesional**.
    - **Prestaciones**.
    - La tabla **Diagnósticos CIE-10** (**Código**, **Descripción**, **Tipo**).
3. Haga clic en **PDF** para descargar el FUA. El documento "Formato FUA *número*" contiene:
    - **I. Datos del asegurado y la atención**: paciente, documento, historia clínica, número de cuenta, seguro, número de FUA, fecha de atención, estado, origen y profesional.
    - **II. Diagnósticos CIE-10**.
    - **III. Prestaciones brindadas**.
    - **Observaciones**, si se registraron.
4. Haga clic en **Cerrar** para ocultar el detalle.

## Cambiar el estado de un FUA

En el detalle del FUA aparecen los botones permitidos según su estado actual:

- **Marcar enviado** / **Marcar pagado**: cambian el estado de inmediato.
- **Observar** y **Anular**: piden un **Motivo**. Escríbalo y haga clic en **Confirmar observado** o **Confirmar anulado**. Para desistir, haga clic en **Cancelar**.

Después de cada cambio aparece el mensaje "Estado actualizado." El motivo queda guardado como observación del FUA y se imprime en el PDF.

## Estados

```mermaid
stateDiagram-v2
    [*] --> generado
    generado --> enviado
    generado --> anulado
    enviado --> observado
    enviado --> pagado
    enviado --> anulado
    observado --> enviado
    observado --> anulado
    pagado --> [*]
    anulado --> [*]
```

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **generado** | El FUA se creó en el sistema. | **Marcar enviado** o **Anular**. |
| **enviado** | El FUA se envió para su evaluación. | **Marcar pagado**, **Observar** o **Anular**. |
| **observado** | El FUA fue observado. | Corregir y **Marcar enviado** de nuevo, o **Anular**. |
| **pagado** | El FUA fue pagado. | Solo consulta y PDF. |
| **anulado** | El FUA fue anulado. | Solo consulta y PDF. |

## Validaciones y mensajes frecuentes

- "Solo se genera FUA de una atención firmada" — La atención aún no está firmada por el médico.
- "Esta atención no está financiada por un seguro que exija FUA (SIS)" — La fuente de financiamiento de la atención no corresponde a un seguro que exige FUA.
- "Esta atención ya tiene un FUA generado" — Ya existe un FUA para esa atención. Búsquelo en la tabla.
- "Indique el motivo al marcar el FUA como observado o anulado" — Escriba el motivo antes de confirmar.
- "Este FUA ya está pagado y no admite más cambios" / "Este FUA ya está anulado y no admite más cambios".
- "No se puede pasar de '*estado*' a '*estado*'" — El cambio no está permitido desde el estado actual. Haga clic en **Actualizar**; quizá otra persona ya cambió el estado.
- "FUA no encontrado" — El FUA no existe en este hospital.
