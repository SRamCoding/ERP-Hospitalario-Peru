# Procedimientos

El módulo **Procedimientos** permite programar, realizar y cancelar procedimientos sobre los pacientes, y definir qué personal está habilitado para ejecutar cada procedimiento. Exige que exista consentimiento informado antes de marcar un procedimiento como realizado.

**Ruta de menú:** Portal Hospital › Procedimientos
**Permiso necesario:** módulo *Procedimientos* habilitado en su perfil.

## Quién lo usa

- **Jefaturas o coordinadores de servicio:** habilitan al personal para cada procedimiento en **Asignaciones**.
- **Médicos y profesionales que ejecutan procedimientos:** programan la atención, confirman el consentimiento, registran los hallazgos o cancelan en **Atenciones**.

## Submódulos

| Opción de menú | Para qué sirve |
|---|---|
| [Asignaciones](asignaciones.md) | Habilitar o retirar al personal responsable de cada procedimiento. |
| [Atenciones](atenciones.md) | Programar, documentar y completar procedimientos con consentimiento informado. |

Los procedimientos que aparecen para elegir provienen del catálogo de tiempos de procedimiento que mantiene el área administrativa del hospital.

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Asignaciones:<br/>habilitar profesional] --> B[Atenciones:<br/>Programar]
    B --> C{¿Consentimiento<br/>registrado?}
    C -- No --> D[Botón Consentimiento]
    D --> E[Realizar + hallazgos]
    C -- Sí --> E
    B --> F[Cancelar + motivo]
```

1. En **Asignaciones**, se habilita a uno o más empleados para cada procedimiento.
2. En **Atenciones**, se programa el procedimiento para un paciente, eligiendo un profesional habilitado.
3. Antes de realizarlo, se confirma el consentimiento informado (al programar o después, con el botón **Consentimiento**).
4. Se pulsa **Realizar** y se registran los hallazgos. Si no se va a realizar, se pulsa **Cancelar** e indica el motivo.

!!! info "Normativa"
    El sistema impide realizar un procedimiento sin consentimiento informado y lo justifica con la Ley N.° 26842 (Ley General de Salud), art. 4.
