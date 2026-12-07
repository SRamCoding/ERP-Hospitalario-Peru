# Gestion Tickets

Este informe muestra cuántas órdenes de laboratorio, órdenes de imágenes y recetas de farmacia se generaron en un rango de fechas, y en qué estado se encuentran.

**Ruta de menú:** Portal Hospital › Informes › Gestion Tickets
**Permiso necesario:** módulo *Informes* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Gestión de Tickets**. Tiene los filtros **Desde** y **Hasta** y el botón **Buscar**. Este informe no tiene descarga en CSV.

Se muestran tres tarjetas:

| Tarjeta | Qué cuenta |
|---|---|
| **Laboratorio** | Órdenes de laboratorio creadas en el rango. |
| **Imagenología** | Órdenes de imágenes creadas en el rango. |
| **Farmacia (recetas)** | Recetas creadas en el rango. |

Cada tarjeta muestra el total en grande y, debajo, una etiqueta por cada estado con su cantidad (por ejemplo, "pendiente: 12"). Los estados son los mismos que se usan en cada módulo de origen. Si no hubo órdenes o recetas en el rango, la tarjeta muestra "Sin movimientos en este rango."

## Consultar el informe

1. Elija las fechas **Desde** y **Hasta**.
2. Haga clic en **Buscar**.
3. Revise el total y el desglose por estado de cada tarjeta.

!!! tip "Consejo"
    Un número alto de órdenes en estado pendiente puede indicar demoras en el área. Para ver lo que está pendiente en este momento, use el [Visor Colas](visor-colas.md).
