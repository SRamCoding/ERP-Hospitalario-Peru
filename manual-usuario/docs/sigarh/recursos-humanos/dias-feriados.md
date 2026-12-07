# Dias Feriados

Calendario de feriados y fechas especiales del hospital. Lo consultan el Registro de Asistencia (que avisa cuando se registra en un feriado) y la programación de roles.

**Ruta de menú:** Portal SIGARH › Recursos Humanos › Dias Feriados
**Permiso necesario:** submódulo *Dias Feriados* del módulo *Recursos Humanos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Días Feriados** («Calendario de fechas especiales del hospital») tiene:

- **Filtros**: un campo **Año** (por defecto, el año actual), una lista de meses (**Todos los meses** o un mes concreto) y los botones **Todos**, **Activos**, **Inactivos**.
- **Tabla** con las columnas **Descripción**, **Fecha** (día de la semana y fecha completa), **Tipo**, **Estado** (**Activo** / **Inactivo**) y **Acciones** (icono del lápiz **Editar** e icono de la papelera **Eliminar**).
- El botón **Nuevo Feriado** en la cabecera.

## Registrar un feriado

1. Haga clic en **Nuevo Feriado**.
2. Complete los datos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Descripción** | Sí | Nombre del feriado. Máximo 150 caracteres. Ej.: Aniversario institucional. |
| **Fecha** | Sí | Día del feriado. |
| **Tipo** | No | Nacional, Regional o Local. Por defecto, Nacional. |
| **Feriado Activo** | — | Interruptor. Viene encendido. |

3. Haga clic en **Crear** para guardar y volver a la lista, o en **Crear y otro** para guardar y registrar otro feriado de inmediato.

## Editar o eliminar un feriado

- Para editar, haga clic en el icono del lápiz, cambie los datos y guarde.
- Para eliminar, haga clic en el icono de la papelera y confirme «Eliminar el feriado "..."?».

## ¿Cómo se usan los feriados en el sistema?

Según la información de la propia pantalla:

- El Registro de Asistencia avisa al elegir una fecha feriada, pero permite registrar.
- La generación de la programación médica omite las fechas feriadas.
- Registrar un feriado no implica una prohibición general de trabajar ese día.
- En los roles de médicos, los feriados **nacionales activos** se consideran al revisar la jornada del médico.

!!! tip "Consejo"
    Registre los feriados con anticipación: la programación de roles del mes los tiene en cuenta al generarse.

## Validaciones y mensajes frecuentes

- «La descripción es requerida» — escriba la descripción.
- «La fecha es requerida» — elija la fecha.
- «Sin feriados en el período seleccionado» — no hay feriados para el año o mes filtrado; cambie los filtros.
