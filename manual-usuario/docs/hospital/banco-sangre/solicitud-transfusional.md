# Solicitud Transfusional

Registra los pedidos de hemocomponentes para un paciente y permite al banco de sangre atenderlos: asignar componentes compatibles del inventario, registrar la prueba cruzada y dispensar.

**Ruta de menú:** Portal Hospital › Banco de Sangre › Solicitud Transfusional
**Permiso necesario:** módulo *Banco de Sangre* habilitado en su perfil.

## Vista general de la pantalla

La pantalla tiene tres partes:

1. **Nueva solicitud**: formulario para registrar un pedido.
2. **Filtro por estado**: botones **Todas**, **pendiente**, **en_pruebas_cruzadas**, **lista_para_dispensar**, **dispensada**, **anulada**.
3. **Lista de solicitudes**: título **N solicitudes** y una tarjeta por solicitud, de la más reciente a la más antigua.

Cada tarjeta muestra:

- Número de solicitud (empieza con TRF), nombre y DNI del paciente.
- Tipo de componente × cantidad, grupo y Rh del paciente y urgencia.
- Una etiqueta con el estado.
- El motivo clínico.
- Si tiene componentes asignados, una tabla con **Componente**, **Grupo/Rh**, **Prueba cruzada** y **Dispensado**, y los botones de acción.

## Registrar una solicitud

1. En **Nueva solicitud**, complete:

    | Campo | Obligatorio | Descripción |
    |---|---|---|
    | **Origen** | Sí | **Consulta Externa (Atención Médica)**, **Emergencia** u **Hospitalización**. |
    | **ID del origen** | Sí | Identificador de la atención médica, la atención de emergencia o la hospitalización del paciente. El paciente se obtiene automáticamente de ese registro. |
    | **Tipo de componente** | Sí | **PAQUETE GLOBULAR**, **PLASMA FRESCO CONGELADO**, **PLAQUETAS**, **CRIOPRECIPITADO** o **SANGRE TOTAL**. |
    | **Cantidad de unidades** | Sí | Mínimo 1. |
    | **Grupo sanguíneo del paciente** | Sí | **A**, **B**, **AB** u **O**. |
    | **Factor Rh del paciente** | Sí | **+** o **-**. |
    | **Urgencia** | Sí | **Rutina**, **Urgente** o **Emergencia**. |
    | **Motivo clínico** | Sí | Justificación de la transfusión. |

2. Pulse **Registrar solicitud**. Aparece "Solicitud registrada." y la solicitud se muestra en la lista en estado **pendiente**.

## Asignar un componente

Disponible cuando la solicitud está **pendiente** o **en_pruebas_cruzadas**.

1. En la tarjeta, abra la lista **Seleccione un componente compatible**. Se muestran los componentes **disponibles** del mismo tipo solicitado, con código, tipo, grupo/Rh y fecha de vencimiento.
2. Elija uno y pulse **Asignar componente**.
3. El sistema valida que el componente esté disponible, que sea del tipo pedido y que sea compatible ABO/Rh con el paciente. Si todo es correcto aparece "Componente asignado.":
    - El componente pasa a **reservado** (deja de estar disponible para otros).
    - La solicitud pasa a **en_pruebas_cruzadas**.
    - Se agrega una fila en la tabla de asignaciones con **Prueba cruzada** = **pendiente**.
4. Repita para cada unidad solicitada.

Si no hay componentes del tipo pedido, la tarjeta muestra "No hay componentes disponibles del tipo solicitado. Revise el inventario."

### Reglas de compatibilidad ABO/Rh

Para **PAQUETE GLOBULAR** y **SANGRE TOTAL** el sistema solo acepta estos grupos del donante:

| Grupo del paciente | Grupos de componente aceptados |
|---|---|
| **O** | O |
| **A** | A, O |
| **B** | B, O |
| **AB** | A, B, AB, O |

Además, a un paciente **Rh -** no se le puede asignar un componente **Rh +**.

Para **PLASMA FRESCO CONGELADO**, **PLAQUETAS** y **CRIOPRECIPITADO** el sistema no aplica una regla automática de grupo: la compatibilidad se confirma con la prueba cruzada.

!!! warning "Importante"
    La lista desplegable muestra todos los componentes disponibles del tipo pedido, sin filtrar por grupo. Si elige uno incompatible, el sistema lo rechaza al pulsar **Asignar componente**.

## Registrar la prueba cruzada

En la fila del componente asignado con **Prueba cruzada** = **pendiente**, pulse:

- **Compatible**: la asignación queda compatible. Cuando todas las asignaciones de la solicitud son compatibles y cubren la **Cantidad de unidades**, la solicitud pasa a **lista_para_dispensar**.
- **Incompatible**: la asignación queda incompatible, el componente vuelve a **disponible** en el inventario y la solicitud regresa a **pendiente**.

Aparece "Resultado de prueba cruzada registrado." El resultado no se puede cambiar después.

## Dispensar

1. En la fila de un componente con prueba **compatible** y **Dispensado** = **No**, pulse **Dispensar**.
2. Aparece "Componente dispensado." El componente pasa a **transfundido** y la columna **Dispensado** muestra **Sí**.
3. Cuando ya no quedan asignaciones sin dispensar, la solicitud pasa a **dispensada**.

## Anular una solicitud

1. En una solicitud **pendiente** o **en_pruebas_cruzadas**, pulse **Anular**.
2. Escriba el motivo en la ventana **Motivo de anulación:** y confirme. Si cancela o deja el motivo vacío, no se anula.
3. Aparece "Solicitud anulada." La solicitud pasa a **anulada** y los componentes que estaban **reservados** vuelven a **disponible**.

## Estados

```mermaid
stateDiagram-v2
    direction LR
    [*] --> pendiente: Registrar solicitud
    pendiente --> en_pruebas_cruzadas: Asignar componente
    en_pruebas_cruzadas --> en_pruebas_cruzadas: Asignar otro componente
    en_pruebas_cruzadas --> pendiente: Prueba cruzada Incompatible
    en_pruebas_cruzadas --> lista_para_dispensar: Todas Compatible y cantidad cubierta
    lista_para_dispensar --> dispensada: Dispensar todas
    en_pruebas_cruzadas --> dispensada: Dispensar todas
    pendiente --> anulada: Anular
    en_pruebas_cruzadas --> anulada: Anular
    dispensada --> [*]
    anulada --> [*]
```

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **pendiente** | Sin componentes reservados. | **Asignar componente**, **Anular**. |
| **en_pruebas_cruzadas** | Hay componentes reservados. | **Asignar componente**, **Compatible** / **Incompatible**, **Dispensar** (los compatibles), **Anular**. |
| **lista_para_dispensar** | Todas las unidades pedidas son compatibles. | **Dispensar**. |
| **dispensada** | Todo lo asignado fue entregado. | Solo consulta. |
| **anulada** | Solicitud cancelada. | Solo consulta. |

## Validaciones y mensajes frecuentes

- "No se encontró el origen clínico indicado" — El **ID del origen** no corresponde a una atención u hospitalización del tipo elegido en **Origen**.
- "El componente está en estado '...', no disponible" — El componente ya fue reservado, dispensado o venció. Pulse otra opción.
- "El tipo de componente no coincide con lo solicitado" — Elija un componente del tipo pedido.
- "Componente ABO/Rh incompatible con el paciente" — Elija otro componente según las reglas de compatibilidad.
- "Ese componente ya está asignado a otra solicitud" — Un componente solo puede asignarse una vez.
- "La solicitud está en estado '...'" — Solo se asignan componentes a solicitudes **pendiente** o **en_pruebas_cruzadas**.
- "Esta asignación ya tiene un resultado de prueba cruzada" — El resultado ya se registró.
- "Solo se dispensan componentes con prueba cruzada compatible" — Registre primero la prueba cruzada.
- "Este componente ya fue dispensado" — Ya se entregó.
- "No se puede anular una solicitud ya dispensada" — Las solicitudes dispensadas no se anulan.
