# Formato HIS

Esta pantalla muestra el reporte estadístico de todas las atenciones firmadas en un rango de fechas, en el formato Anexo 4B HIS-MINSA, y permite descargarlo en un archivo CSV.

**Ruta de menú:** Portal Hospital › HIS › Formato HIS
**Permiso necesario:** módulo *HIS* habilitado en su perfil.

## Vista general de la pantalla

En la parte superior se lee: "Reporte estadístico de toda atención firmada (cualquier financiador), formato Anexo 4B HIS-MINSA. Una fila por diagnóstico."

**Filtros:** **Desde** y **Hasta** (ambas fechas obligatorias). Al abrir la pantalla, el rango es del primer día del mes actual hasta hoy, y el reporte se carga automáticamente.

**Botones:** **Buscar** (muestra el reporte del rango) y **CSV** (descarga el reporte del rango).

Encima de la tabla se indica la cantidad de filas (por ejemplo, "85 registros"). La tabla muestra primero las atenciones más recientes.

| Columna | Qué muestra |
|---|---|
| **Fecha** | Fecha y hora en que se firmó la atención. |
| **Origen** | **C. Externa** (Consulta Externa) o **Emergencia**. |
| **Paciente** | Nombre completo del paciente. |
| **DNI** | Documento del paciente, o "NN" si no tiene. |
| **HC** | Número de historia clínica, o "—". |
| **Edad/Sexo** | Edad y sexo del paciente. |
| **Distrito** | Distrito de procedencia del paciente, o "—" si no está registrado. |
| **Financiador** | Seguro o fuente de financiamiento de la cita o admisión, o "No especificado". |
| **Diagnóstico** | Código CIE-10 y descripción, o "—" si la atención no tiene diagnóstico. |
| **Profesional** | Médico que firmó la atención. |
| **Servicio** | Especialidad o servicio de la atención. En Emergencia, el servicio de emergencia de la admisión. |

!!! note "Una fila por diagnóstico"
    Si una atención tiene dos diagnósticos, aparece en dos filas. Una atención firmada sin diagnóstico también se reporta, en una sola fila con el diagnóstico en blanco, porque la atención sí ocurrió.

## Consultar el reporte de un rango de fechas

1. Elija la fecha **Desde** y la fecha **Hasta**.
2. Haga clic en **Buscar**.
3. Revise la tabla. Si no hay atenciones firmadas en el rango, aparece "Sin registros para este rango de fechas."

## Descargar el reporte en CSV

1. Elija el rango con **Desde** y **Hasta** (no es necesario hacer clic en **Buscar** antes).
2. Haga clic en **CSV**.
3. Se descarga el archivo `formato-his.csv`, que puede abrir con Excel u otra hoja de cálculo.

El archivo incluye las mismas atenciones que la tabla y, además, el tipo de atención y el tipo de diagnóstico de cada fila.

## Validaciones y mensajes frecuentes

- "Sin registros para este rango de fechas." — No hay atenciones firmadas en esas fechas. Verifique el rango o confirme con los médicos que hayan firmado sus atenciones.
- "No se pudo completar la operación." — Ocurrió un problema al generar el reporte. Vuelva a intentarlo.

!!! tip "Consejo"
    Si una atención no aparece, revise en Consulta Externa o Emergencia que esté **firmada**. Las atenciones en borrador no se incluyen.
