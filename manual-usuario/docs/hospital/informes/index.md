# Informes

El módulo **Informes** reúne reportes de gestión que se calculan automáticamente con la información que registran los demás módulos: productividad de los médicos, indicadores de hospitalización, uso de cupos, volumen de órdenes y recetas, colas de pacientes en tiempo real y referencias a otros establecimientos.

**Ruta de menú:** Portal Hospital › Informes
**Permiso necesario:** módulo *Informes* habilitado en su perfil.

!!! note "Nota"
    Todas las pantallas de Informes son **solo de consulta**. No se registra ni se modifica nada desde aquí. Si un dato es incorrecto, debe corregirse en el módulo donde se registró.

## ¿Quién usa este módulo?

- **Dirección y jefaturas de servicio:** revisan la productividad, la ocupación de camas y el uso de cupos.
- **Personal de Estadística e Informática:** obtiene los indicadores del periodo y descarga los reportes en CSV.
- **Coordinadores de turno:** vigilan las colas de pacientes con el **Visor Colas**.

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Reporte por Medico](reporte-medico.md) | Citas y atenciones firmadas de cada médico en un rango de fechas. |
| [Reportes de Hospitalizacion](reportes-hospitalizacion.md) | Ingresos, altas, promedio de estancia, días-cama y ocupación. |
| [Gestion Cupos](gestion-cupos.md) | Cupos totales, usados y disponibles de cada programación médica. |
| [Gestion Tickets](gestion-tickets.md) | Cantidad de órdenes de laboratorio, de imágenes y de recetas por estado. |
| [Visor Colas](visor-colas.md) | Pacientes y órdenes que están esperando en este momento en cada área. |
| [Externos](externos.md) | Referencias emitidas a otros establecimientos y tiempo hasta la contrarreferencia. |

## Cómo se usan los filtros

Casi todos los informes tienen el mismo filtro:

- **Desde** y **Hasta**: rango de fechas, ambas obligatorias. Al abrir la pantalla vienen con el primer día del mes actual y la fecha de hoy, y el informe se carga automáticamente.
- **Buscar**: vuelve a calcular el informe con el rango elegido.
- **CSV** (solo en **Reporte por Medico**, **Gestion Cupos** y **Externos**): descarga el informe del rango en un archivo que se abre con Excel.

El **Visor Colas** no tiene filtro de fechas: muestra la situación del momento y tiene el botón **Actualizar**.

## Flujo típico de trabajo

1. Al cierre del mes, abra cada informe que necesite con el rango del mes.
2. Revise las cifras en pantalla.
3. Descargue el CSV cuando necesite trabajar los datos en una hoja de cálculo o adjuntarlos a un informe.
4. Durante la jornada, use el **Visor Colas** para detectar áreas con muchos pacientes esperando.

## Validaciones y mensajes frecuentes

- "fecha_hasta no puede ser anterior a fecha_desde" — La fecha **Hasta** es anterior a **Desde**. Corrija el rango.
- "No se pudo completar la operación." — Ocurrió un problema al calcular el informe. Vuelva a intentarlo.
