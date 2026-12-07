# Infraestructura Hospitalaria

El grupo **Infraestructura Hospitalaria** describe la estructura física de internamiento del hospital: los **Pisos**, las **Salas** de cada servicio y las **Camas** individuales.

**Ruta de menú:** SIGARH › Infraestructura Hospitalaria
**Permiso necesario:** módulo *Infraestructura Hospitalaria* habilitado en su perfil. Pisos, Salas y Camas pueden concederse por separado.

## Quién lo usa

- Personal de planeamiento o administración que define la infraestructura del hospital.
- Jefaturas de servicio o enfermería que necesitan poner una cama en mantenimiento o reservarla.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Pisos](pisos.md) | Registrar los niveles físicos del hospital. |
| [Salas](salas.md) | Registrar las salas o habitaciones de cada servicio, su capacidad y generar sus camas. |
| [Camas](camas.md) | Registrar camas individuales, su tipo y su estado. |

## Qué depende de esta configuración

!!! info "Las camas de SIGARH son las del Panel de Camas"
    Las camas que se configuran aquí son exactamente las que aparecen en Portal Hospital › Hospitalizacion › [Panel de Camas](../../hospital/hospitalizacion/panel-camas.md). Solo se muestran allí las camas con **Cama Activa** encendido. El panel muestra el código, el nombre, el tipo, el estado, la sala y el servicio que se registraron en SIGARH.

| Configuración | Dónde se usa |
|---|---|
| **Pisos** activos | Filtro por piso del [Panel de Camas](../../hospital/hospitalizacion/panel-camas.md); selector **Piso** de [Consultorios](../infraestructura/consultorios.md); asignación de servicios a pisos en SIGARH › Mantenimiento › Servicios. |
| **Camas** activas | [Panel de Camas](../../hospital/hospitalizacion/panel-camas.md) y la asignación de cama al hospitalizar a un paciente. Cuando se interna a un paciente, la cama pasa a **Ocupada** automáticamente. |
| Estado de las camas | Bloque **Estado de camas** del [Escritorio](../escritorio.md) de SIGARH. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A["Pisos"] --> B["Servicios<br/>(Mantenimiento)"]
    B --> C["Salas"]
    T["Catalogos<br/>Tipos Cama"] --> D
    C -- "Generar camas" --> D["Camas"]
    D --> E["Panel de Camas<br/>(Portal Hospital)"]
```

1. Cree los [Pisos](pisos.md).
2. En SIGARH › Mantenimiento › Servicios, asigne cada servicio a su piso.
3. Registre los tipos de cama en [Catalogos](../infraestructura/catalogos.md), categoría **Tipos Cama**.
4. Cree las [Salas](salas.md) de cada servicio con su capacidad.
5. Desde la lista de Salas use **Generar camas** para crear de golpe las camas que faltan, o créelas una a una en [Camas](camas.md).
6. Las camas activas aparecen de inmediato en el Panel de Camas del Portal Hospital.
