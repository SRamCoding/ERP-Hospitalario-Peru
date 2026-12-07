# Hospitalizacion

El módulo **Hospitalizacion** gestiona la estancia del paciente internado: su ingreso a una cama, el seguimiento diario con notas de evolución, las interconsultas a otras especialidades, los consentimientos informados y el alta.

**Ruta de menú:** Portal Hospital › Hospitalizacion
**Permiso necesario:** módulo *Hospitalizacion* habilitado en su perfil. La pantalla **Seguimiento Paciente** también está disponible con el módulo *Seguimiento*.

## Quién lo usa

- **Médicos de hospitalización:** admiten pacientes derivados de Emergencia, registran notas de evolución, solicitan interconsultas, registran consentimientos informados y dan de alta.
- **Enfermería:** registra notas de evolución de enfermería desde **Seguimiento Paciente**. Las cuentas con rol de enfermera solo ven esa pestaña.
- **Jefaturas y admisión hospitalaria:** consultan la ocupación en el **Panel de Camas** y el **Censo Diario**.

## Submódulos

| Opción de menú | Para qué sirve |
|---|---|
| [Hospitalizaciones](hospitalizaciones.md) | Admitir pacientes desde Emergencia, ver la ficha de cada hospitalización y dar de alta. |
| [Panel de Camas](panel-camas.md) | Ver en tiempo real qué camas están disponibles, ocupadas, reservadas o en mantenimiento. |
| [Seguimiento Paciente](seguimiento-paciente.md) | Registrar notas de evolución de los pacientes internados. |
| [Censo Diario](censo-diario.md) | Reporte de pacientes internados en una fecha, con ingresos y altas del día. |
| [Interconsultas](interconsultas.md) | Lista de interconsultas intrahospitalarias (de Hospitalización y de Emergencia). |
| [Consentimientos Inf.](consentimientos.md) | Lista de todos los consentimientos informados registrados. |

Dentro de las pantallas del módulo, en la parte superior aparecen pestañas (**Hospitalizaciones**, **Seguimiento Paciente**, **Censo Diario**, **Interconsultas**, **Consentimientos**) para pasar rápidamente de una a otra.

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Emergencia indica destino Hospitalización] --> B[Admitir desde Emergencia<br/>y asignar cama]
    B --> C[Cama pasa a Ocupada]
    C --> D[Notas de evolución diarias]
    D --> E[Interconsulta / Consentimiento<br/>si se necesitan]
    E --> F[Dar de alta]
    F --> G[Cama vuelve a Disponible]
```

1. En Emergencia, el médico indica que el paciente debe hospitalizarse. El paciente queda "esperando cama".
2. En **Hospitalizaciones**, el médico usa **Admitir desde Emergencia**, elige al paciente y una cama disponible. El sistema genera el número de hospitalización y marca la cama como ocupada.
3. Durante la estancia, médicos y enfermeras registran notas de evolución (ver [Seguimiento Paciente](seguimiento-paciente.md)).
4. Si hace falta, el médico solicita una interconsulta o registra el consentimiento informado para un procedimiento.
5. Al terminar la estancia, el médico registra el **Resumen de alta** y pulsa **Dar de alta**. La cama queda disponible de nuevo.
6. Cada día se puede consultar o exportar el [Censo Diario](censo-diario.md).

!!! note "Nota"
    Si un paciente internado fallece y se emite su certificado desde [Defunciones](../salud-ambiental/index.md) indicando el origen Hospitalización, la hospitalización cambia automáticamente al estado **fallecido**.
