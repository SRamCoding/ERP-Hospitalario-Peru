# Escritorio

Página de inicio del Portal SIGARH. Reúne accesos rápidos a las pantallas más usadas y un resumen con indicadores de personal, asistencia, solicitudes y camas del hospital.

**Ruta de menú:** SIGARH › Escritorio
**Permiso necesario:** cualquier usuario con acceso a SIGARH. Cada bloque del resumen solo aparece si su perfil tiene habilitado el módulo correspondiente (vea [Qué bloques ve cada perfil](#que-bloques-ve-cada-perfil)).

## Vista general de la pantalla

La pantalla se divide en tres zonas, de arriba hacia abajo:

1. **Accesos rápidos**, con el título **¿Qué deseas realizar hoy?**
2. La cabecera **Resumen SIGARH**, con la fecha de hoy.
3. Los indicadores y gráficos del resumen.

### Accesos rápidos

Seis botones grandes que llevan directamente a cada pantalla:

| Botón | Lleva a |
|---|---|
| **Empleados** | Recursos Humanos › Empleados |
| **Asistencia** | Recursos Humanos › Registro de Asistencia |
| **Vacaciones** | Movimientos › Justificacion y Vacaciones |
| **Licencias** | Movimientos › Estado Licencia |
| **Papeletas** | Movimientos › Papeletas › Estado de Papeletas |
| **Camas** | Infraestructura Hospitalaria › [Camas](infraestructura-hospitalaria/camas.md) |

!!! note "Nota"
    Los seis botones se muestran siempre. Si su perfil no tiene permiso para una de esas pantallas, el sistema no le dejará trabajar en ella aunque haga clic en el botón.

### Cabecera del resumen

Muestra el título **Resumen SIGARH** y, debajo, la fecha de hoy escrita completa (día de la semana, día, mes y año).

Si su perfil incluye el módulo *Movimientos* y hay solicitudes por revisar, a la derecha aparece un aviso de color ámbar con el texto "N solicitudes pendientes".

## Indicadores principales

En la primera fila aparecen hasta cuatro tarjetas:

| Tarjeta | Qué muestra |
|---|---|
| **Total Empleados** | Número total de empleados registrados, con el detalle de cuántos están activos e inactivos. |
| **Asistencia Hoy** | Personas con asistencia registrada hoy (incluye presentes, tardanzas y ausencias justificadas), el porcentaje sobre el personal activo y el número de ausentes. La barra se pinta en verde si el porcentaje es 80 % o más, y en ámbar si es menor. |
| **Solicitudes Pendientes** | Total de solicitudes por aprobar, desglosado en **Vac** (vacaciones), **Lic** (licencias), **Pap** (papeletas) y **CT** (cambios de turno). |
| **Justificaciones Pend.** | Justificaciones que esperan revisión, con el texto "Por revisar en RRHH". |

!!! tip "Consejo"
    Si en **Asistencia Hoy** aparece "Porcentaje no disponible", es porque su perfil no tiene permiso sobre *Empleados*: el sistema no puede calcular el porcentaje sin conocer el total de personal activo.

## Gráficos y listas

| Bloque | Qué muestra |
|---|---|
| **Tendencia de solicitudes** (Ultimos 6 meses) | Gráfico de áreas con la cantidad mensual de vacaciones, licencias, papeletas y cambios de turno. |
| **Empleados por estado** | Gráfico circular: **Trabajando**, **En vacaciones**, **En licencia** e **Inactivos**, con el total al centro. |
| **Asistencia semanal** (Ultimas 5 semanas) | Barras con el número de presentes por semana. La barra es verde cuando asistió el 80 % o más, y ámbar cuando asistió menos. Si no hay datos, dice "Sin registros de asistencia". |
| **Movimientos del mes** | Cuatro recuadros con lo registrado en el mes actual: **Vacaciones**, **Licencias**, **Papeletas** y **Cambios turno**. Haga clic en un recuadro para ir a su pantalla. |
| **Altas de empleados** (Por mes) | Barras con la cantidad de empleados incorporados cada mes. |
| **Distribucion por genero** | Gráfico circular: **Masculino**, **Femenino** y **Sin registrar**. |
| **Estado de camas** | Porcentaje de ocupación y número total de camas, una barra de colores y el conteo de camas **Ocupadas**, **Disponibles**, **Reservadas** y **Mantenimiento**. El enlace **Ver todas** abre la pantalla [Camas](infraestructura-hospitalaria/camas.md). Si no hay camas, dice "Sin camas registradas". |
| **Ultimas vacaciones** | Las solicitudes de vacaciones más recientes, con el nombre del empleado, el tipo, las fechas y el estado (**Pendiente**, **Aprobado** o **Rechazado**). Haga clic en una fila para abrir la solicitud, o en **Ver todas** para ir a la lista completa. |
| **Ultimas licencias** | Las licencias más recientes, con la fecha de trámite, las fechas de la licencia y su estado. Funciona igual que el bloque anterior. |

## Qué bloques ve cada perfil

El Escritorio solo muestra datos de los módulos que su perfil tiene habilitados:

| Si su perfil tiene acceso a... | Verá |
|---|---|
| Recursos Humanos › Empleados | **Total Empleados**, **Empleados por estado**, **Altas de empleados**, **Distribucion por genero** |
| Recursos Humanos › Registro de Asistencia | **Asistencia Hoy**, **Asistencia semanal** |
| Recursos Humanos › Justificaciones e Inasistencias | **Justificaciones Pend.** |
| Cualquier opción de Movimientos | **Solicitudes Pendientes**, **Tendencia de solicitudes**, **Movimientos del mes** y el aviso de solicitudes pendientes |
| Movimientos › Justificacion y Vacaciones | **Ultimas vacaciones** |
| Movimientos › Tramitar Licencia o Estado Licencia | **Ultimas licencias** |
| Infraestructura Hospitalaria › Camas | **Estado de camas** |

En los bloques de movimientos, cada tipo de solicitud solo se cuenta si usted tiene permiso sobre ese tipo. Por ejemplo, si solo tiene acceso a Papeletas, los contadores de vacaciones o licencias aparecerán en cero.

## Validaciones y mensajes frecuentes

- "Tu perfil no tiene módulos habilitados para mostrar aquí. Pide a un administrador que revise tus permisos." — Su perfil no incluye ninguno de los módulos que alimentan el resumen. Use el menú lateral para ir a las pantallas que sí tiene habilitadas, o pida a su administrador que revise su perfil.
- "No se pudo cargar el dashboard" — Hubo un problema al obtener los datos. Haga clic en **Reintentar**.
