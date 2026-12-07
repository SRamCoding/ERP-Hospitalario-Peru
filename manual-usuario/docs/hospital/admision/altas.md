# Altas

En esta pantalla se consultan las altas de pacientes registradas en Hospitalización (alta médica) y en Emergencia (atenciones con destino ALTA). Es una vista de **solo lectura** para el cierre administrativo: desde aquí no se registra ni se modifica ninguna alta.

**Ruta de menú:** Portal Hospital › Admisión › Altas
**Permiso necesario:** módulo *Admisión* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Altas de Pacientes**. En la cabecera está el botón **Actualizar**, que vuelve a cargar la lista.

**Filtros:**

| Filtro | Descripción |
|---|---|
| **Desde** | Fecha inicial del alta. |
| **Hasta** | Fecha final del alta. |
| **Buscar (nombre, DNI)** | Parte del nombre del paciente o de su DNI. |

Pulse **Buscar** para aplicar los filtros. Sin filtros se muestran todas las altas.

**Tabla:** el título indica cuántas altas se encontraron. Las altas se ordenan de la más reciente a la más antigua.

| Columna | Qué muestra |
|---|---|
| **Origen** | **Hospitalización** o **Emergencia**. |
| **Paciente** | Nombre completo. |
| **DNI** | Documento del paciente, o **NN** si no está identificado. |
| **N.°** | Número de hospitalización (en altas de Hospitalización) o número de cuenta de la admisión (en altas de Emergencia). |
| **Fecha alta** | Fecha y hora del alta. |
| **Servicio** | Servicio de emergencia (solo en altas de Emergencia). |
| **Resumen** | Resumen del alta (Hospitalización) o plan de tratamiento (Emergencia). Si el texto es largo, se muestra recortado. |

Si no hay resultados, verá *Sin altas para estos filtros.*

## Consultar las altas de un periodo

1. Elija la fecha **Desde** y la fecha **Hasta**.
2. Si busca un paciente, escriba su nombre o DNI en **Buscar (nombre, DNI)**.
3. Pulse **Buscar**.

## ¿Qué altas aparecen?

- **Hospitalización:** hospitalizaciones cuyo estado es *alta*. La fecha que se usa es la fecha de alta registrada en Hospitalización.
- **Emergencia:** atenciones de emergencia **firmadas** cuyo destino es **ALTA**. La fecha que se usa es la fecha en que se firmó la atención.

!!! note "Nota"
    Si un alta no aparece, verifique en el módulo de origen que se haya completado: en Hospitalización, que se haya registrado el alta; en Emergencia, que la atención tenga destino ALTA y esté firmada.

## Validaciones y mensajes frecuentes

- "No se pudo completar la operación." — Error al cargar las altas. Pulse **Actualizar** o vuelva a intentarlo.
