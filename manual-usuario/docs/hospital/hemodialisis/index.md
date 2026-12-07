# Hemodialisis

El módulo **Hemodialisis** gestiona el programa de terapia de reemplazo renal: la inscripción de pacientes al programa (acceso vascular, peso seco, turno y frecuencia) y el registro de cada sesión de hemodiálisis.

**Ruta de menú:** Portal Hospital › Hemodialisis
**Permiso necesario:** módulo *Hemodialisis* habilitado en su perfil.

## Quién lo usa

- **Nefrólogos y personal de la unidad de hemodiálisis**: inscriben pacientes, programan sesiones y registran su resultado.

## Submódulos

| Opción de menú | Para qué sirve |
|---|---|
| [Hemodialis](hemodialis.md) | Inscribir pacientes en el programa y cambiar su estado (transferido, trasplantado, fallecido, alta). |
| [Sesiones](sesiones.md) | Programar sesiones, iniciarlas, completarlas o suspenderlas. |

## Flujo típico de trabajo

```mermaid
stateDiagram-v2
    [*] --> programada: Programar
    programada --> en_curso: Iniciar
    programada --> no_asistio: No asistió
    programada --> suspendida: Suspender
    en_curso --> completada: Completar
    en_curso --> suspendida: Suspender
```

1. En **Hemodialis**, inscriba al paciente en el programa. Queda en estado **activo**.
2. En **Sesiones**, programe cada sesión del paciente (solo pacientes activos).
3. Al conectar al paciente, pulse **Iniciar**; al terminar, pulse **Completar** e ingrese el peso post-sesión. El sistema calcula la ultrafiltración.
4. Si el paciente deja el programa, cambie su estado en **Hemodialis**.
