# Nutricion

El grupo **Nutricion** controla las raciones alimentarias que el servicio de nutrición entrega al personal del hospital: se registran por persona y fecha, se entregan buscando por DNI y se resumen en un reporte diario. También permite anotar los cambios de turno del personal de nutrición.

**Ruta de menú:** SIGARH › Nutricion
**Permiso necesario:** módulo *Nutricion* habilitado en su perfil. Cada submódulo se concede por separado; por ejemplo, un perfil puede tener solo **Entrega de Raciones**.

## Quién lo usa

- Personal administrativo de nutrición, que registra las raciones del día.
- Personal de cocina o distribución, que entrega las raciones.
- Jefatura de nutrición, que revisa el reporte y los cambios de turno.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Registro de Raciones](registro-de-raciones.md) | Registrar qué ración corresponde a cada persona en una fecha. |
| [Entrega de Raciones](entrega-de-raciones.md) | Buscar por DNI y confirmar la entrega. |
| [Generar Reportes](generar-reportes.md) | Ver el resumen diario de raciones entregadas y pendientes. |
| [Cambios de Turno](cambios-de-turno.md) | Anotar el traspaso entre turnos del personal de nutrición. |

## Qué depende de esta configuración

Este grupo trabaja por sí solo dentro de SIGARH; ningún módulo del Portal Hospital usa estos registros.

## Flujo típico de trabajo

```mermaid
flowchart LR
    A["Registro de Raciones<br/>(Pendiente)"] --> B["Entrega de Raciones<br/>(búsqueda por DNI)"]
    B --> C["Entregado"]
    C --> D["Generar Reportes"]
    C --> E["Cambios de Turno"]
```

1. Al inicio del día se registran las raciones de cada persona en **Registro de Raciones**. Cada ración nace como **Pendiente**.
2. Al momento de servir, el personal busca a la persona por DNI en **Entrega de Raciones** y confirma la entrega. También puede entregarse con el botón **Entregar** desde la lista de registro.
3. Durante o al final del día, la jefatura revisa **Generar Reportes**.
4. Al terminar cada turno, se registra el traspaso en **Cambios de Turno**.

## Estados de una ración

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | La ración está registrada pero aún no se entregó. | Entregarla. |
| **Entregado** | La ración ya fue entregada. | Nada: no se puede volver a entregar. |
