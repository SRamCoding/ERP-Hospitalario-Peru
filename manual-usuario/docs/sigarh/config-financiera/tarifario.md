# Tarifario

Define los precios de los servicios del hospital por tipo de servicio, especialidad y seguro. Caja usa estas tarifas para calcular cuánto cobrar.

**Ruta de menú:** SIGARH › Config. Financiera › Tarifario
**Permiso necesario:** módulo *Config. Financiera*, submódulo *Tarifario*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Tarifario** ("Precios por servicio, especialidad y seguro que aplica Caja al cobrar"). Arriba a la derecha está el botón **Nueva tarifa**.

### Filtros

- Buscador **Buscar servicio, código, especialidad o seguro...**
- Selector de tipo: **Todos los tipos**, **Consulta externa**, **Emergencia**, **Procedimiento**, **Hospitalización** u **Otros**.

### Tabla

Las tarifas se ordenan alfabéticamente por servicio.

| Columna | Contenido |
|---|---|
| **Servicio** | Descripción del servicio. |
| **Código** | Código (o "—"). |
| **Tipo** | Tipo de servicio. |
| **Especialidad** | Especialidad, o **Todas** si es una tarifa general. |
| **Seguro** | Seguro, o **Particular** si no tiene seguro. |
| **Precio** | Precio en soles (por ejemplo, "S/ 25.00"). |
| **Activo** | Visto verde si está activa; aspa gris si no. |
| (última columna) | Enlace **Editar**. |

## Registrar una tarifa

1. Haga clic en **Nueva tarifa**.
2. Escriba el **Servicio**.
3. Elija el **Tipo de servicio**.
4. Elija la **Especialidad** o deje **Todas (tarifa general)**.
5. Elija el **Seguro / financiador** o deje **Particular / sin seguro**.
6. Ingrese el **Precio (S/)**.
7. Haga clic en **Guardar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Servicio** | Sí | Por ejemplo, "Consulta externa - Medicina Interna". Máximo 255 caracteres. |
| **Código** | No | Máximo 50 caracteres. |
| **Tipo de servicio** | Sí | **Consulta externa** (por defecto), **Emergencia**, **Procedimiento**, **Hospitalización** u **Otros**. |
| **Especialidad** | No | Especialidades activas. **Todas (tarifa general)** si aplica a cualquier especialidad. |
| **Seguro / financiador** | No | Seguros registrados en [Seguros](seguros.md). **Particular / sin seguro** si no hay financiador. |
| **Precio (S/)** | No | Número igual o mayor que 0. |
| **Activo** | No | Casilla marcada por defecto. Solo las tarifas activas se aplican. |

!!! note "Una tarifa por pagador"
    Cada tarifa aplica a un solo pagador. Para cobrar distinto a SIS, EsSalud y particular, cree una tarifa para cada uno.

## Cómo elige Caja la tarifa

Debajo del formulario, el sistema le recuerda cómo se usa el tipo elegido:

- **Consulta externa** y **Emergencia**: Caja aplica esta tarifa al cobrar. Busca, en este orden, la tarifa activa del mismo tipo que coincida con:
    1. la especialidad **y** el seguro del paciente;
    2. solo el seguro (tarifa con especialidad **Todas**);
    3. solo la especialidad (tarifa **Particular / sin seguro**);
    4. la tarifa general (especialidad **Todas** y **Particular / sin seguro**).
- **Procedimiento**, **Hospitalización** y **Otros**: la tarifa queda registrada en el catálogo de servicios, pero Caja hoy solo cobra con tarifario la consulta externa y la emergencia.

!!! info "Laboratorio e imágenes"
    Los exámenes de laboratorio e imagenología no usan el tarifario: toman el precio de su propio catálogo en [Examenes de Laboratorio](../laboratorio/index.md) y [Examenes de Imagenologia](../imagenologia/index.md).

!!! tip "Consejo"
    Cree siempre una tarifa general de **Consulta externa** y otra de **Emergencia** (especialidad **Todas** y **Particular / sin seguro**). Así Caja siempre encontrará un precio aunque no exista una tarifa más específica.

El seguro del paciente se reconoce por el texto de su fuente de financiamiento, que debe coincidir con el nombre del seguro registrado (vea [Seguros](seguros.md)).

## Editar una tarifa

1. Haga clic en **Editar** en la fila de la tarifa.
2. Cambie los datos.
3. Haga clic en **Guardar cambios**.

Para dejar de aplicar una tarifa, desmarque **Activo** y guarde.

## Dónde se usa

- Portal Hospital › Caja: cálculo del monto de consulta externa y emergencia.
- Portal Hospital › Fact - Config › Catalogo de Servicios: consulta del catálogo de servicios con sus precios.

## Validaciones y mensajes frecuentes

- "Ingrese la descripción del servicio." — Complete el campo **Servicio**.
- "El seguro indicado no existe en este hospital." / "La especialidad indicada no existe en este hospital." — Recargue la página y vuelva a elegir.
- "Error al guardar" — Inténtelo de nuevo.
