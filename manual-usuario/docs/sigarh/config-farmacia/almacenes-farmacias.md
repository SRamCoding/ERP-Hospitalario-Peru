# Almacenes / Farmacias

Registra los establecimientos y depósitos del hospital que manejan existencias: farmacias, almacén central, laboratorio y puntos de dispensación.

**Ruta de menú:** SIGARH › Config. Farmacia › Almacenes / Farmacias
**Permiso necesario:** módulo *Config. Farmacia*, submódulo *Almacenes / Farmacias*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Almacenes / Farmacias** ("Establecimientos y depósitos que manejan existencias"). Arriba a la derecha está el botón **Nuevo Almacén**.

### Indicadores

| Indicador | Qué muestra |
|---|---|
| **Total** | Almacenes registrados. |
| **Activos** | Almacenes activos. |
| **Despachan recetas** | Almacenes marcados para despachar recetas médicas. |
| **Inactivos** | Almacenes inactivos. |

### Filtros

- Buscador **Buscar por nombre o código...**
- Selector de tipo: **Todos los tipos**, **Farmacia**, **Almacén Central**, **Laboratorio** o **Dispensación**.
- Selector de despacho: **Despacho: todos**, **Solo despachan recetas** o **No despachan**.
- Botones **Todos**, **Activos** e **Inactivos**.

### Tabla

| Columna | Contenido |
|---|---|
| **Código** | Código interno. |
| **Nombre** | Nombre y, debajo, la ubicación física si se registró. |
| **Tipo** | Farmacia, Almacén Central, Laboratorio o Dispensación. |
| **Financiamiento** | SISMED, Donaciones, Mixto o "—". |
| **Despacha recetas** | **Sí** o **No**. |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | **Editar** (lápiz) y **Eliminar** (papelera). |

## Registrar un almacén o farmacia

1. Haga clic en **Nuevo Almacén**.
2. Complete el **Código interno** y el **Nombre**.
3. Elija el **Tipo** y, si corresponde, la **Fuente de financiamiento**.
4. Opcionalmente describa la **Ubicación física**.
5. Revise los interruptores **Despacha recetas médicas** y **Almacén Activo**.
6. Haga clic en **Crear**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Código interno** | Sí | Por ejemplo, "FAR-001". Máximo 20 caracteres, único en el hospital. Se guarda en mayúsculas. |
| **Nombre** | Sí | Por ejemplo, "Farmacia Principal". Máximo 100 caracteres. |
| **Tipo** | Sí | **Farmacia** (por defecto), **Almacén Central**, **Laboratorio** o **Dispensación**. |
| **Fuente de financiamiento** | No | **Sin especificar**, **SISMED**, **Donaciones** o **Mixto**. |
| **Ubicación física** | No | Texto libre (por ejemplo, "Piso 1, ala norte"). No se vincula con pisos, salas ni camas. |
| **Despacha recetas médicas** | No | Encendido por defecto. |
| **Estado** (**Almacén Activo**) | No | Encendido por defecto. |

!!! tip "Consejo"
    Use prefijos consistentes: FAR- para farmacias, ALM- para almacenes, DIS- para dispensación.

## Editar un almacén

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos y haga clic en **Guardar Cambios**.

Desactivar un almacén lo saca de los selectores del Portal Hospital pero conserva su historial de movimientos. No se puede desactivar si todavía tiene existencias con stock.

## Eliminar un almacén

1. Haga clic en el icono de la papelera (**Eliminar**).
2. Confirme el mensaje "Eliminar el almacén ...?".

!!! warning "Importante"
    No se puede eliminar un almacén con stock mayor que cero ni uno que ya fue usado en operaciones de farmacia. En esos casos, desactívelo.

## Validaciones y mensajes frecuentes

- "El código es requerido" / "El nombre es requerido" — Complete el campo indicado.
- "Ya existe un almacén con el código ..." — Use otro código.
- "No se puede desactivar: el almacén tiene existencias con stock mayor que cero" — Transfiera o dé salida a las existencias en Farmacia antes de desactivarlo.
- "No se puede eliminar: el almacén tiene existencias con stock mayor que cero" — Igual que el caso anterior.
- "No se puede eliminar: el almacén está siendo usado en operaciones de farmacia" — Desactívelo en lugar de eliminarlo.
