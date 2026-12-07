# Especialidades

Cartera de especialidades y subespecialidades del hospital. Parte de un catálogo oficial (CONAREME) que el hospital activa o desactiva, y permite agregar registros propios. Solo las opciones activas se ofrecen al registrar especialidades en la ficha de un empleado y en el Portal Hospital (APP).

**Ruta de menú:** Portal SIGARH › Recursos Humanos › Especialidades
**Permiso necesario:** submódulo *Especialidades* del módulo *Recursos Humanos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Especialidades y subespecialidades** («Cartera hospitalaria organizada por especialidad principal»). En la cabecera se ve una etiqueta con la **Categoría** del hospital y el botón **Nueva especialidad**.

- **Tarjetas de resumen**: **Especialidades**, **Subespecialidades**, **Opciones en cartera** (activas) y **Asignaciones RR. HH.** (cuántas veces se han asignado a empleados).
- **Buscador** «Buscar especialidad o subespecialidad...» (busca por nombre o código).
- **Filtros**: **Todas**, **En cartera** (activas), **Sugeridas** (recomendadas para la categoría del hospital) y **No activas**.
- **Lista de especialidades principales**. Cada fila muestra:
    - El nombre y etiquetas: **Oficial** (catálogo oficial) u **Hospital** (registro propio), y **Sugerida** cuando se recomienda para la categoría del hospital.
    - El código, el número de subespecialidades y el número de asignaciones.
    - El icono del lápiz (**Ver o editar**).
    - Un interruptor con el estado **En cartera** o **No activa**.

Haga clic en el nombre o en la flecha de una especialidad para desplegar sus **Subespecialidades**. Cada subespecialidad tiene su propio interruptor de estado y, en el encabezado del bloque, el enlace **+ Agregar subespecialidad**.

## Activar o desactivar una especialidad en la cartera

1. Ubique la especialidad o subespecialidad.
2. Haga clic en su interruptor. El cambio se guarda de inmediato.

Al desactivar una opción, se oculta en los nuevos registros, pero se conserva su historial.

## Crear una especialidad o subespecialidad propia

1. Haga clic en **Nueva especialidad** (o en **+ Agregar subespecialidad** dentro de una especialidad: el formulario se abre con el tipo y la especialidad principal ya elegidos).
2. Se abre **Nuevo registro hospitalario**. Complete los datos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo** | Sí | Especialidad o Subespecialidad. |
| **Especialidad principal** | Sí, si es subespecialidad | Especialidad a la que pertenece. Solo aparece cuando el tipo es Subespecialidad. |
| **Nombre** | Sí | Hasta 100 caracteres. No puede repetirse dentro del mismo tipo. |
| **Código interno** | No | Hasta 20 caracteres. Ej.: ESP-LOCAL-01. |
| **Disponible en SIGARH y APP** | — | Interruptor de estado. Viene encendido. |
| **Descripción / notas** | No | Texto libre. |

3. Haga clic en **Crear registro**.

## Editar una especialidad

1. Haga clic en el icono del lápiz (**Ver o editar**) o en el nombre de una subespecialidad.
2. La pantalla muestra si es un **Registro oficial CONAREME** o un **Registro del hospital**.
    - En un registro oficial solo puede cambiar **Descripción / notas** y el estado **Disponible en SIGARH y APP**; el tipo, la especialidad principal, el nombre y el código están protegidos.
    - En un registro del hospital puede cambiar todos los campos.
3. Haga clic en **Guardar cambios**.

El panel lateral muestra la fuente del registro, la especialidad principal (si es subespecialidad) y cuántas asignaciones de personal tiene.

## Eliminar una especialidad propia

1. Abra la especialidad y haga clic en **Eliminar** (solo aparece en registros del hospital).
2. Confirme el mensaje.

## Validaciones y mensajes frecuentes

- «Ya existe un registro del mismo tipo con ese nombre.» — use otro nombre.
- «Selecciona la especialidad principal» / «La especialidad principal no existe en este hospital.» / «Selecciona una especialidad principal válida.» — elija la especialidad principal de la subespecialidad.
- «Las especialidades oficiales no se eliminan; puedes desactivarlas de la cartera del hospital.» — use el interruptor de estado.
- «No se puede eliminar: contiene N subespecialidad(es).» — elimine o reasigne primero sus subespecialidades.
- «No se puede eliminar: la especialidad está asignada a N empleado(s).» — desactívela en lugar de eliminarla.

!!! note "Nota"
    En los roles de turno de médicos, el sistema exige que el médico tenga una especialidad activa compatible con el servicio del rol. Ver [Creación de Roles](../roles-de-turno/creacion-de-roles.md).
