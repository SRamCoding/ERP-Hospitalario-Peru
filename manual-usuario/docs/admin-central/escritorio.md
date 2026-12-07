# Escritorio

El **Escritorio** es la pantalla de inicio del portal Admin Central. Ofrece accesos rápidos a las tareas más frecuentes, un resumen en cifras de toda la red hospitalaria y avisos sobre lo que necesita atención.

**Ruta de menú:** Admin Central › Escritorio
**Permiso necesario:** cuenta del panel Admin Central.

## Vista general de la pantalla

De arriba hacia abajo, el Escritorio muestra:

1. **¿Qué deseas realizar hoy?**: tarjetas de acceso rápido.
2. **Tu red hospitalaria, en cifras**: avisos del estado del sistema y cuatro indicadores principales.
3. **Notificaciones** y **Usuarios recientes**.
4. Gráficos de actividad y distribución.
5. Indicadores adicionales.
6. Tabla **Hospitales recientes**.

## Accesos rápidos

Haga clic en cualquiera de estas tarjetas para ir directamente a la pantalla:

| Tarjeta | Lleva a |
|---|---|
| **Crear hospital** | Asistente de registro de hospital. Vea [Hospitales](hospitales.md#registrar-un-hospital-nuevo). |
| **Módulos** | [Catálogo de módulos](catalogo-modulos.md) |
| **Dependencias** | [Dependencias entre módulos](dependencias-modulos.md) |
| **Niveles MINSA** | [Niveles hospitalarios](niveles-hospitalarios.md) |
| **Usuarios** | [Usuarios por hospital](usuarios-por-hospital.md) |
| **Auditoría** | [Auditoria del ERP](auditoria.md#auditoria-del-erp) |
| **Reporte mensual** | [Reportes mensuales](reportes.md#reportes-mensuales) |
| **Hosp. × módulos** | [Hospitales y Módulos](reportes.md#hospitales-y-modulos) |

## Estado del sistema

Debajo del título **Tu red hospitalaria, en cifras** aparece uno de estos avisos:

| Aviso | Significado | Qué hacer |
|---|---|---|
| **Todo en orden: sin hospitales con error, sin auditoría pendiente de escribir, Redis y Celery respondieron.** | Todo funciona con normalidad. Indica además hace cuántos minutos se verificó. | Nada. |
| **Sin hospitales con error ni auditoría pendiente, pero no se pudo confirmar el estado de Redis/Celery en este momento.** | No se pudo comprobar el estado de los servicios internos que procesan tareas en segundo plano. | Vuelva a cargar la página más tarde; si persiste, avise al soporte técnico. |
| Tarjetas de alerta | Hay algo que requiere atención (ver abajo). | Haga clic en la tarjeta para ir a la pantalla correspondiente. |

Las tarjetas de alerta posibles son:

- **"N hospital(es) con error de aprovisionamiento"** (con el detalle de cuántos están pendientes): lleva a [Hospitales](hospitales.md), donde puede revisar y reintentar.
- **"N eventos de auditoría sin escribir"**: hay eventos de auditoría que no se pudieron guardar. Lleva a [Auditoria del ERP](auditoria.md#eventos-de-auditoria-pendientes), donde puede reintentarlos.
- **Conteo de usuarios incompleto**: alguno de los hospitales no respondió al contar usuarios (indica cuántos sí respondieron). Lleva a [Usuarios por hospital](usuarios-por-hospital.md).
- **Redis y Celery no responden**, **Redis no responde** o **Sin workers de Celery activos**: los servicios que procesan tareas en segundo plano no están disponibles; la creación de hospitales y otras tareas automáticas se verán afectadas. Avise al soporte técnico.

## Indicadores principales

Cada tarjeta es un enlace a la pantalla relacionada:

| Indicador | Qué muestra |
|---|---|
| **Hospitales activos** | Hospitales activos, y debajo cuántos hay registrados en total. |
| **Cuentas totales** | Cuentas de usuario en toda la plataforma, y cuántas están activas. Si algún hospital no respondió, aparece "Datos parciales" con cuántos se consultaron. |
| **Módulos habilitados** | Total de asignaciones de módulos activas en los hospitales, y cuántos tipos de módulo distintos hay. |
| **Eventos de auditoría** | Eventos registrados en las **Últimas 24 horas**. |

## Notificaciones y usuarios recientes

- **Notificaciones**: las 5 notificaciones más recientes, con el número de **sin leer**. Haga clic en una para marcarla como leída e ir a la pantalla relacionada.
- **Usuarios recientes**: las últimas cuentas creadas, con su hospital, el panel (**Admin ERP**, **Hospitalario** o **SIGARH**) y hace cuánto se crearon.

## Gráficos

| Gráfico | Qué muestra |
|---|---|
| **Hospitales registrados por mes** | Hospitales creados en los últimos 6 meses y el total del período. |
| **Usuarios por panel** | Proporción (%) de cuentas del panel APP (Hospitalario) frente a SIGARH. |
| **Usuarios por panel (APP / SIGARH)** | Cantidad de cuentas de cada panel, sin contar las cuentas del Admin Central. |
| **Eventos de auditoría** | Cantidad de eventos por tipo de acción. |
| **Actividad por hora** | Eventos registrados hoy por franja horaria, con la hora **Pico**. Pase el puntero sobre una barra para ver la cantidad. |
| **Hospitales por nivel** | Cuántos hospitales hay en cada nivel MINSA. |
| **Hospitales con más módulos** | Los 4 hospitales con más módulos activos (**Top 4**). |

## Indicadores adicionales y hospitales recientes

- Cuatro tarjetas resumen: **Hospitales registrados** (total histórico), **Hospitales activos**, **Usuarios activos** y **Eventos hoy**.
- **Hospitales recientes** (**Últimos 5**): tabla con **Nombre**, **Nivel MINSA**, **Estado** (**Activo**/**Inactivo**) y **Módulos** (cantidad). El enlace **Ver todos** abre la lista completa de [Hospitales](hospitales.md). Si todavía no hay hospitales, se muestra el botón **Crear el primero**.

## Validaciones y mensajes frecuentes

- "No se pudo cargar el dashboard: ..." — no se pudieron obtener las cifras. Recargue la página; si persiste, avise al soporte técnico.
- "No se pudieron cargar los hospitales recientes" — falló solo la tabla inferior; el resto del Escritorio sigue disponible.
