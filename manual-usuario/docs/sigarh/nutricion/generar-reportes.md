# Generar Reportes

Muestra el resumen de raciones de un día: cuántas se registraron, cuántas se entregaron y cuántas siguen pendientes, con el detalle por tipo de ración.

**Ruta de menú:** SIGARH › Nutricion › Generar Reportes
**Permiso necesario:** módulo *Nutricion*, submódulo *Generar Reportes*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Reporte de Raciones** ("Resumen diario de raciones entregadas"). Tiene un campo **Fecha:** que por defecto es hoy. El reporte se genera solo al abrir la pantalla y cada vez que cambia la fecha.

### Resumen

| Indicador | Qué muestra |
|---|---|
| **Total Raciones** | Raciones registradas en la fecha. |
| **Entregadas** | Raciones ya entregadas. |
| **Pendientes** | Raciones que faltan entregar. |

### Distribución por Tipo

Para cada tipo de ración registrado ese día (DESAYUNO, ALMUERZO, CENA, REFRIGERIO) se muestra "entregadas/total" y una barra de avance.

## Consultar el reporte de otro día

1. Cambie la **Fecha:**.
2. El reporte se actualiza automáticamente.

## Validaciones y mensajes frecuentes

- "Generando reporte..." — El sistema está calculando los datos; espere unos segundos.
- "No se pudo generar el reporte" — Haga clic en **Reintentar**.
