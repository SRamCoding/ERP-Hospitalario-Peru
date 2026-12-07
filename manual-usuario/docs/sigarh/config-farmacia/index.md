# Config. Farmacia

El grupo **Config. Farmacia** define los maestros con los que trabaja la farmacia del hospital: los establecimientos que manejan existencias (**Almacenes / Farmacias**) y el catálogo de productos (**Medicamentos e Insumos**).

**Ruta de menú:** SIGARH › Config. Farmacia
**Permiso necesario:** módulo *Config. Farmacia* habilitado en su perfil. Cada submódulo puede concederse por separado.

## Quién lo usa

- Jefatura de farmacia o químico farmacéutico responsable del catálogo.
- Personal de logística que registra almacenes.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Almacenes / Farmacias](almacenes-farmacias.md) | Registrar farmacias, almacenes y puntos de dispensación. |
| [Medicamentos e Insumos](medicamentos-e-insumos.md) | Registrar los productos con sus datos sanitarios, de control y de cadena de frío. |

## Qué depende de esta configuración

| Configuración | Dónde se usa en el Portal Hospital |
|---|---|
| **Almacenes / Farmacias** activos | Portal Hospital › Farmacia: almacén de origen y destino en [ingresos y salidas de almacén y farmacia](../../hospital/farmacia/movimientos-almacen-farmacia.md), y en [Saldos](../../hospital/farmacia/saldos-existencias.md). |
| **Medicamentos e Insumos** activos | Portal Hospital › Farmacia ([Recetas](../../hospital/farmacia/recetas.md), movimientos, saldos, [Venta Farmacia](../../hospital/farmacia/venta-farmacia.md)), las recetas de la atención médica y el Catálogo de Bienes e Insumos de Fact - Config. |

!!! note "Nota"
    Registrar un almacén o un producto no crea existencias. El stock por lote, el vencimiento y el costo se manejan en los procesos de inventario del módulo Farmacia del Portal Hospital.

## Flujo típico de trabajo

1. Registre en [Catalogos](../infraestructura/catalogos.md) los valores de la categoría **Tipos Producto** (por ejemplo, medicamento, insumo).
2. Cree los almacenes y farmacias en [Almacenes / Farmacias](almacenes-farmacias.md).
3. Registre los productos en [Medicamentos e Insumos](medicamentos-e-insumos.md).
4. En el Portal Hospital, Farmacia registra los ingresos de mercadería a esos almacenes y empieza a dispensar.
