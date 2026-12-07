# Camas

Registra las camas individuales del hospital: su código, nombre, ubicación, tipo y estado.

**Ruta de menú:** SIGARH › Infraestructura Hospitalaria › Camas
**Permiso necesario:** módulo *Infraestructura Hospitalaria*, submódulo *Camas*, habilitado en su perfil.

!!! info "Relación con el Panel de Camas"
    Las camas configuradas en esta pantalla son las que aparecen en Portal Hospital › Hospitalizacion › [Panel de Camas](../../hospital/hospitalizacion/panel-camas.md). Solo se muestran allí las camas con **Cama Activa** encendido. El código, nombre, tipo, estado, sala y servicio que ve el personal de hospitalización son los registrados aquí.

## Vista general de la pantalla

La pantalla se titula **Camas** ("Camas individuales, ubicación, tipo y estado"). Arriba a la derecha está el botón **Nueva Cama**.

### Indicadores

Cuatro tarjetas con el número de camas en cada estado: **Disponibles**, **Ocupadas**, **Mantenimiento** y **Reservadas**.

### Filtros

- Buscador **Buscar cama por codigo o nombre...**
- Botones **Todas**, **Disponible**, **Ocupada**, **Mantenimiento** y **Reservada**, cada uno con su conteo.
- Número de resultados y botón **Limpiar**.

### Tabla

| Columna | Contenido |
|---|---|
| **Codigo** | Código único de la cama. |
| **Nombre** | Nombre o descripción. |
| **Sala** | Sala donde está la cama. |
| **Tipo** | Tipo de cama. |
| **Estado** | Estado actual. Si la cama está desactivada, se añade la etiqueta **Inactiva**. |
| **Acciones** | **Cambiar estado**, **Editar** (lápiz) y **Eliminar** (papelera). |

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Disponible** | Cama libre para recibir un paciente. | Asignarla al hospitalizar; cambiarla a Mantenimiento o Reservada. |
| **Ocupada** | Hay un paciente internado en la cama. El sistema la marca así automáticamente al hospitalizar al paciente. | La cama se libera al registrar el alta en el módulo de Hospitalización. No se puede eliminar. |
| **Mantenimiento** | Cama fuera de servicio temporalmente. | Volver a Disponible cuando esté lista. |
| **Reservada** | Cama apartada para un ingreso previsto. | Volver a Disponible o asignarla. |

!!! note "Estado y Cama Activa son independientes"
    El **Estado** indica la situación de la cama en el día a día. El interruptor **Cama Activa** indica si la cama existe en operación: una cama inactiva no aparece en el Panel de Camas, sea cual sea su estado.

## Crear una cama

1. Haga clic en **Nueva Cama**.
2. Opcionalmente elija un **Piso** para filtrar las salas.
3. Elija la **Sala**. Al elegirla se completan el servicio, el piso y los textos de **Ubicación**. Si la cama no pertenece a una sala registrada, deje **Sin sala (solo texto)** y escriba la ubicación a mano.
4. Escriba el **Codigo** y el **Nombre / Descripción**.
5. Elija el **Tipo de cama** y el **Estado**.
6. Revise el interruptor **Cama Activa**.
7. Si hace falta, ajuste los textos de **Ubicación (texto, editable)**: Sala, Piso y Servicio.
8. Haga clic en **Crear Cama**, o en **Crear y otro** (conserva el tipo de cama elegido).

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Piso** | No | Auxiliar: solo filtra las salas. |
| **Sala** | No | Al elegirla se completan servicio y piso. |
| **Codigo** | Sí | Por ejemplo, "UCI-01". Único en el hospital, máximo 20 caracteres. Se escribe automáticamente en mayúsculas. |
| **Nombre / Descripción** | Sí | Por ejemplo, "Cama 1 — Sala A". Máximo 100 caracteres. |
| **Tipo de cama** | Sí | Opciones del catálogo **Tipos Cama** (vea [Catalogos](../infraestructura/catalogos.md)). |
| **Estado** | Sí | **Disponible** por defecto. |
| **Estado de habilitación** (**Cama Activa**) | No | Encendido por defecto. |
| **Ubicación (texto, editable)** | No | Textos de Sala, Piso y Servicio que se muestran en los listados y en el Panel de Camas. |

!!! tip "Consejo"
    Para crear varias camas de una sala de golpe, use **Generar camas** desde la lista de [Salas](salas.md).

## Cambiar el estado de una cama

1. En la fila de la cama, haga clic en **Cambiar estado**.
2. En la ventana, elija el **Nuevo estado**.
3. Haga clic en **Cambiar**.

!!! warning "Importante"
    Si la cama tiene un paciente internado, no podrá cambiar su estado aquí. El alta del paciente debe registrarse desde el módulo de Hospitalización, que libera la cama automáticamente.

## Editar una cama

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos y haga clic en **Guardar Cambios**.

## Eliminar una cama

1. Haga clic en el icono de la papelera (**Eliminar**).
2. Confirme el mensaje "Eliminar la cama ...?".

Una cama **Ocupada** no se puede eliminar. Si una cama deja de usarse, puede desactivarla apagando **Cama Activa**.

## Validaciones y mensajes frecuentes

- "El código es requerido" / "El nombre es requerido" / "El tipo de cama es requerido" — Complete el campo indicado.
- "Ya existe una cama con el código ..." — Use otro código; deben ser únicos en todo el hospital.
- "Configúralos en Infraestructura → Catálogos ("tipos_cama")" — No hay tipos de cama registrados. Créelos en [Catalogos](../infraestructura/catalogos.md).
- "Esta cama tiene una hospitalización activa; el alta del paciente debe registrarse desde el módulo de Hospitalización, no cambiando el estado aquí." — Registre el alta en el Portal Hospital.
- "No se puede eliminar una cama ocupada." — Espere al alta del paciente.
- "El piso indicado no coincide con el piso de la sala seleccionada." / "El servicio indicado no coincide con el servicio de la sala seleccionada." — Vuelva a elegir la sala para que se completen sus datos.
- "No se pudo cambiar el estado" — Revise el mensaje de la ventana e inténtelo de nuevo.
