# Salas

Registra las salas o habitaciones de cada servicio y la cantidad de camas previstas en cada una. Desde esta pantalla también puede **generar automáticamente** las camas que faltan para completar la capacidad de una sala.

**Ruta de menú:** SIGARH › Infraestructura Hospitalaria › Salas
**Permiso necesario:** módulo *Infraestructura Hospitalaria*, submódulo *Salas*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Salas** ("Ambientes por servicio y su capacidad de camas"). Arriba a la derecha está el botón **Nueva Sala**.

### Indicadores

| Indicador | Qué muestra |
|---|---|
| **Total Salas** | Salas registradas. |
| **Capacidad Total** | Suma de las capacidades de todas las salas. |
| **Camas Disponibles** | Camas disponibles en todas las salas. |
| **Camas Ocupadas** | Camas ocupadas en todas las salas. |

### Filtros

- Buscador **Buscar sala por nombre o codigo...**
- Selector de piso (**Todos los pisos** o uno en particular).
- Número de resultados y botón **Limpiar**.

### Tabla

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre de la sala. |
| **Codigo** | Código corto (o "-"). |
| **Piso** | Piso de la sala. |
| **Servicio** | Servicio responsable. |
| **Capacidad** | Número previsto de camas. |
| **Camas** | Camas registradas sobre la capacidad (por ejemplo, "3/6") y el detalle "N disp · N ocup". |
| **Acciones** | **Generar camas** (solo si faltan camas), **Editar** (lápiz) y **Eliminar** (papelera). |

## Crear una sala

1. Haga clic en **Nueva Sala**.
2. Opcionalmente elija un **Piso**: sirve solo para filtrar la lista de servicios.
3. Elija el **Servicio** responsable. Si el servicio tiene un piso asignado, el campo **Piso** se completa solo.
4. Escriba el **Nombre de la sala** y, si quiere, un **Codigo**.
5. Indique la **Capacidad** (número de camas previstas).
6. Haga clic en **Crear Sala**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Piso** | No | Filtra los servicios por piso (auxiliar). |
| **Servicio** | Sí | Servicios registrados en SIGARH › Mantenimiento › Servicios. |
| **Nombre de la sala** | Sí | Por ejemplo, "Habitación 301". Máximo 100 caracteres. |
| **Codigo** | No | Por ejemplo, "H301". Máximo 30 caracteres. También sirve de prefijo al generar camas. |
| **Capacidad** | Sí | Número entero, mínimo 1. |
| **Estado** (**Sala Activa**) | No | Encendido por defecto. |

!!! tip "Consejo"
    Defina un código corto y una capacidad realista: la generación automática crea las camas que falten para llegar a ese número.

## Generar camas de una sala

El botón **Generar camas** aparece en la fila de una sala cuando tiene menos camas que su capacidad.

1. Haga clic en **Generar camas** en la fila de la sala.
2. En la ventana **Generar camas** verá cuántas camas faltan.
3. Revise el **Prefijo del código**. Viene con el código de la sala; por ejemplo, con "H" se generan H01, H02, etc.
4. Elija el **Tipo de cama**.
5. Haga clic en **Generar**.

Cada cama generada:

- recibe un código formado por el prefijo y un número de dos cifras, saltando los códigos que ya existan en el hospital;
- se llama "Cama NN - *nombre de la sala*";
- toma el piso y el servicio de la sala;
- queda en estado **Disponible** y activa, por lo que aparece de inmediato en el [Panel de Camas](../../hospital/hospitalizacion/panel-camas.md) del Portal Hospital.

!!! note "Nota"
    Si no hay tipos de cama para elegir, verá el aviso "Configura los tipos de cama en Infraestructura → Catálogos (categoría "tipos_cama")". Regístrelos en [Catalogos](../infraestructura/catalogos.md), categoría **Tipos Cama**.

## Editar una sala

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos. Debajo de **Capacidad** verá cuántas camas tiene registradas la sala.
3. Haga clic en **Guardar Cambios**.

Si cambia el **Servicio** o el **Piso** de una sala, el cambio se aplica también a todas las camas que ya pertenecen a esa sala.

## Eliminar una sala

1. Haga clic en el icono de la papelera (**Eliminar**).
2. Confirme el mensaje "Eliminar la sala ...?".

!!! warning "Importante"
    No se puede eliminar una sala que tenga camas ocupadas.

## Validaciones y mensajes frecuentes

- "El servicio es requerido" — Elija un servicio.
- "El nombre de la sala es requerido" — Complete el nombre.
- "La capacidad debe ser al menos 1" — Ingrese un número igual o mayor que 1.
- "El piso indicado no existe en este hospital." / "El servicio indicado no existe en este hospital." — Recargue la página y vuelva a elegir.
- "No se puede eliminar: la sala tiene N cama(s) ocupada(s)." — Espere a que se registre el alta de esos pacientes en Hospitalización.
- "No se pudieron generar las camas por un conflicto de código con otra operación simultánea; reintente." — Otra persona estaba creando camas al mismo tiempo. Vuelva a hacer clic en **Generar**.
- "No se pudieron generar las camas" — Revise el mensaje mostrado en la ventana e inténtelo de nuevo.
