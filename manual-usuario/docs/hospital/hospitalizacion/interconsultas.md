# Interconsultas

Lista única de las interconsultas intrahospitalarias: las solicitadas para pacientes hospitalizados y las de pacientes que están en Emergencia. Desde aquí también se registra la interconsulta de un paciente que Emergencia derivó a otra especialidad.

**Ruta de menú:** Portal Hospital › Hospitalizacion › Interconsultas
**Permiso necesario:** módulo *Hospitalizacion* habilitado en su perfil.

## Vista general de la pantalla

- **Cabecera:** título **Hospitalización · Interconsultas**, botones **Actualizar** y **Admitir Interconsulta desde Emergencia**.
- **Tabla Interconsultas intrahospitalarias**, con las urgentes primero y luego las más recientes:

| Columna | Contenido |
|---|---|
| **Origen** | **Hospitalización** o **Emergencia**. |
| **N.°** | Número de hospitalización o número de cuenta de Emergencia. |
| **Paciente** | Nombre del paciente. |
| **Especialidad** | Especialidad a la que se dirige. |
| **Motivo** | Motivo de la interconsulta. |
| **Urgente** | Sí / No. |
| **Estado** | pendiente, programada o atendida. |
| (acción) | Para las de origen Hospitalización, el icono del ojo abre la ficha de la hospitalización. |

!!! note "Nota"
    Las interconsultas de Consulta Externa no aparecen aquí: se gestionan como citas desde Admisión.

## Solicitar una interconsulta para un paciente de Emergencia

Solo aparecen los pacientes a los que el médico de Emergencia les indicó como destino una interconsulta y que aún no la tienen registrada.

1. Haga clic en **Admitir Interconsulta desde Emergencia**. Se abre el panel **Solicitar interconsulta para paciente de Emergencia**.
2. Haga clic sobre el paciente (número de cuenta, nombre y DNI). Si no hay ninguno, verá "No hay pacientes de Emergencia esperando interconsulta.".
3. Complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Especialidad** | Sí | Especialidad destino. |
| **Urgente** | No | **No** o **Sí**. |
| **Motivo** | Sí | Hasta 4000 caracteres. |

4. Haga clic en **Solicitar interconsulta**. Verá "Interconsulta solicitada.".

## Solicitar una interconsulta para un paciente hospitalizado

Se hace desde la ficha de la hospitalización. Vea [Hospitalizaciones › Solicitar una interconsulta](hospitalizaciones.md#solicitar-una-interconsulta).

## Validaciones y mensajes frecuentes

- "Este destino ya fue resuelto" / "Esta atención de emergencia ya generó una interconsulta" — otro usuario ya registró la interconsulta.
- "Seleccione una especialidad activa de este hospital" — elija otra especialidad.
