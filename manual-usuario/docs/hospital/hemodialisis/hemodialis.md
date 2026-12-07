# Hemodialis

Registro de los pacientes inscritos en el programa de hemodiálisis. En pantalla se muestra con el título **Programa de Hemodiálisis**.

**Ruta de menú:** Portal Hospital › Hemodialisis › Hemodialis
**Permiso necesario:** módulo *Hemodialisis* habilitado en su perfil.

## Vista general de la pantalla

- **Inscribir paciente en el programa:** formulario de inscripción.
- **Filtros por estado:** **Todos**, **activo**, **transferido**, **trasplantado**, **fallecido**, **alta**.
- **Tabla** (con el total de pacientes):

| Columna | Contenido |
|---|---|
| **Paciente** | Nombre y DNI. |
| **Diagnóstico** | Diagnóstico CIE-10, si se registró. |
| **Acceso** | Tipo de acceso vascular. |
| **Peso seco** | En kg. |
| **Turno** | Turno habitual y frecuencia semanal (por ejemplo, "MAÑANA · 3x/sem"). |
| **Últ. sesión** | Fecha de la última sesión completada. |
| **Estado** | activo, transferido, trasplantado, fallecido o alta. |
| (acción) | **Cambiar estado** (solo pacientes activos). |

## Inscribir un paciente en el programa

1. Complete el formulario **Inscribir paciente en el programa**:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **ID del paciente** | Sí | Identificador interno del paciente en el sistema. |
| **ID de diagnóstico CIE-10 (opcional, ej. N18.x)** | No | Identificador del diagnóstico en el catálogo del hospital. |
| **ID del médico nefrólogo (opcional)** | No | Identificador interno del empleado. |
| **Acceso vascular** | Sí | **Fístula arteriovenosa (FAV)** (por defecto), **Catéter venoso central** o **Injerto**. |
| **Fecha de creación del acceso** | No | Fecha. |
| **Peso seco (kg)** | Sí | Mayor a 0; admite un decimal. |
| **Turno habitual** | Sí | **Mañana** (por defecto), **Tarde** o **Noche**. |
| **Frecuencia semanal** | Sí | Entre 1 y 7 sesiones por semana (por defecto, 3). |
| **Observaciones** | No | Texto libre. |

2. Haga clic en **Inscribir**. Verá "Paciente inscrito en el programa.".

El paciente queda en estado **activo** y la fecha de ingreso al programa es la del día del registro.

!!! warning "Importante"
    En esta versión, el paciente, el diagnóstico y el médico se ingresan mediante su identificador interno del sistema, no con un buscador.

## Cambiar el estado de un paciente

Solo se puede cambiar el estado de pacientes **activos**, y el cambio es definitivo desde esta pantalla.

1. Haga clic en **Cambiar estado** en la fila del paciente.
2. En la ventana, escriba el nuevo estado exactamente como se indica: **transferido**, **trasplantado**, **fallecido** o **alta**.
3. Haga clic en **Aceptar**. Verá "Estado actualizado.".

## Estados del paciente

| Estado | Significado |
|---|---|
| **activo** | En el programa; se le pueden programar sesiones. |
| **transferido** | Derivado a otro establecimiento. |
| **trasplantado** | Recibió trasplante renal. |
| **fallecido** | Falleció. |
| **alta** | Salió del programa. |

## Validaciones y mensajes frecuentes

- "Este paciente ya está inscrito en el programa de hemodiálisis" — cada paciente se inscribe una sola vez.
- "Paciente no encontrado" — revise el identificador.
- "peso_seco_kg debe ser mayor a 0" / "frecuencia_semanal debe estar entre 1 y 7".
- "estado debe ser uno de: …" — escribió un estado no válido al cambiar el estado; use exactamente uno de los listados, en minúsculas.
- "El paciente ya está en estado '…'" — el paciente ya no está activo.
