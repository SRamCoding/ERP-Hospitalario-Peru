# Banco de Sangre

El módulo **Banco de Sangre** registra todo el recorrido de la sangre en el hospital: el donante, la extracción de la unidad, el tamizaje serológico, el fraccionamiento en hemocomponentes, el inventario con sus fechas de vencimiento y, por último, la atención de las solicitudes transfusionales de los pacientes con asignación, prueba cruzada y dispensación. Cada paso queda en un kardex para garantizar la trazabilidad.

**Ruta de menú:** Portal Hospital › Banco de Sangre
**Permiso necesario:** módulo *Banco de Sangre* habilitado en su perfil.

!!! info "Normativa"
    La cabecera de las pantallas del módulo hace referencia a **PRONAHEBAS** y a la **Ley N.° 26454**.

## ¿Quién lo usa?

- **Personal del banco de sangre** (tecnólogos médicos, médico responsable): registra donantes, extracciones, tamizaje, fraccionamiento; asigna componentes, registra pruebas cruzadas y dispensa.
- **Personal de los servicios clínicos** (Consulta Externa, Emergencia, Hospitalización) que registra solicitudes transfusionales, siempre que tenga habilitado el módulo.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Solicitud Transfusional](solicitud-transfusional.md) | Registrar pedidos de sangre para un paciente, asignar componentes compatibles, registrar la prueba cruzada y dispensar. |
| [Movimientos](movimientos.md) | Donantes, extracción y tamizaje de unidades, fraccionamiento, inventario de componentes y kardex de movimientos. |

## Flujo típico de punta a punta

1. **Registrar al donante** en [Movimientos › Donantes](movimientos.md#donantes).
2. **Registrar la extracción** de la unidad de sangre (grupo, Rh, peso, hemoglobina, presión arterial) en [Movimientos › Unidades](movimientos.md#unidades).
3. **Registrar el tamizaje serológico** (VIH, Hepatitis B, Hepatitis C, Sífilis, Chagas). Si algún marcador es reactivo o se indica un motivo de diferimiento, la unidad queda **No apto** y se descarta.
4. **Fraccionar** la unidad apta en componentes (paquete globular, plasma, plaquetas, crioprecipitado o sangre total). Cada componente recibe un código y una fecha de vencimiento, y entra al inventario como **disponible**.
5. **Recibir la solicitud transfusional** del servicio clínico en [Solicitud Transfusional](solicitud-transfusional.md).
6. **Asignar un componente** del inventario: el sistema verifica tipo y compatibilidad ABO/Rh y lo reserva.
7. **Registrar la prueba cruzada**: **Compatible** o **Incompatible**.
8. **Dispensar** el componente compatible para su transfusión.
9. Consultar la **trazabilidad** en [Movimientos › Kardex](movimientos.md#kardex).

## Estados de la unidad de sangre

```mermaid
stateDiagram-v2
    direction LR
    [*] --> extraida: Registrar extracción
    extraida --> descartada: Tamizaje reactivo o motivo de diferimiento
    extraida --> fraccionada: Tamizaje apto + Producir componentes
    descartada --> [*]
    fraccionada --> [*]
```

## Estados del componente sanguíneo

| Estado | Significado | Cómo llega a este estado |
|---|---|---|
| **disponible** | En inventario, listo para asignarse. | Al fraccionar la unidad; o al liberarse una reserva. |
| **reservado** | Asignado a una solicitud, en espera de prueba cruzada o dispensación. | Al usar **Asignar componente**. |
| **transfundido** | Entregado para transfusión. | Al pulsar **Dispensar**. |
| **vencido** | Pasó su fecha de vencimiento sin usarse. | Automáticamente, al consultar el inventario. |

## Estados de la solicitud transfusional

| Estado | Significado |
|---|---|
| **pendiente** | Registrada, sin componentes asignados (o liberada tras una prueba incompatible). |
| **en_pruebas_cruzadas** | Tiene componentes reservados a la espera del resultado de la prueba cruzada. |
| **lista_para_dispensar** | Todas las asignaciones son compatibles y cubren la cantidad pedida. |
| **dispensada** | Todos los componentes asignados fueron dispensados. |
| **anulada** | Cancelada; los componentes reservados vuelven al inventario. |

El detalle de las transiciones está en [Solicitud Transfusional](solicitud-transfusional.md#estados).
