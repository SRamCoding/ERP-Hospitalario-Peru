# Fact - Config

El módulo **Fact - Config** permite consultar, desde el Portal Hospital, los dos catálogos que usa la facturación del hospital: los bienes e insumos (medicamentos y productos de farmacia) y los servicios con sus tarifas. Es un módulo **solo de consulta**.

**Ruta de menú:** Portal Hospital › Fact - Config
**Permiso necesario:** módulo *Fact - Config* habilitado en su perfil.

## Quién lo usa

- **Cajeros y personal de facturación**: verifican el precio de un servicio o producto antes de cobrar o para responder consultas del paciente.
- **Personal de farmacia**: revisa los datos de un producto (DCI, registro sanitario, condición de venta).

## Submódulos

| Opción del menú | Para qué sirve | Página del manual |
|---|---|---|
| **Catalogo de Bienes e Insumos** | Consultar medicamentos y productos con su precio referencial. | [Catálogo de Bienes e Insumos](catalogo-bienes-insumos.md) |
| **Catalogo de Servicios** | Consultar las tarifas de los servicios por especialidad y seguro. | [Catálogo de Servicios](catalogo-servicios.md) |

Ambas pantallas tienen el título **Fact - Config · *nombre del catálogo*** y pestañas para pasar de una a otra.

## Dónde se administran estos catálogos

En la pantalla aparece el aviso "Catálogo administrado en SIGARH · … Solo consulta desde aquí.":

- Los bienes e insumos se registran en SIGARH › **Config. Farmacia**.
- Los servicios y tarifas se registran en SIGARH › **Config. Financiera**.

Para crear o modificar un registro, comuníquese con el personal que administra esos catálogos en SIGARH.

## Relación con otros módulos

- Las tarifas del **Catálogo de Servicios** son las que usa [Caja](../caja/index.md) para calcular el cargo de las consultas externas y de emergencia.
- Los productos del **Catálogo de Bienes e Insumos** son los que se mueven en [Farmacia](../farmacia/index.md).
