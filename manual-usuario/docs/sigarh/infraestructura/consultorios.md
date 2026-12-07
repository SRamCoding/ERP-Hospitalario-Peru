# Consultorios

Registra los ambientes de consulta externa del hospital. Cada consultorio puede ubicarse en un piso y tener una especialidad fija. Después, en el Portal Hospital, se les asigna médico y turno en Programación Médica.

**Ruta de menú:** SIGARH › Infraestructura › Consultorios
**Permiso necesario:** módulo *Infraestructura*, submódulo *Consultorios*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Consultorios** ("Ambientes de consulta para la programación médica"). Arriba a la derecha está el botón **Nuevo Consultorio**.

### Indicadores

| Indicador | Qué muestra |
|---|---|
| **Total Consultorios** | Número de consultorios registrados. |
| **Activos** | Consultorios activos. |
| **Con Especialidad** | Consultorios que tienen una especialidad fija. |
| **Capacidad Total** | Suma de la capacidad física de todos los consultorios. |

### Filtros

- Buscador **Buscar consultorio por nombre...**
- Botones **Todos**, **Activos** e **Inactivos**, cada uno con su conteo.
- Número de resultados y, si aplicó algún filtro, el botón **Limpiar**.

### Tabla

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del consultorio. |
| **Especialidad** | Especialidad fija o **Uso general** si no tiene. |
| **Piso** | Piso donde se ubica (o "-"). |
| **Capacidad** | Pacientes que caben físicamente. |
| **Equipamiento** | Equipos disponibles (o "-"). |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | **Editar** (lápiz) y **Eliminar** (papelera). |

Al pie puede elegir cuántas filas ver **Por página** y moverse entre páginas.

## Crear un consultorio

1. Haga clic en **Nuevo Consultorio**.
2. Escriba el **Nombre del consultorio**.
3. Si el consultorio es de una sola disciplina, elija la **Especialidad fija**. Si no, deje **Uso general (sin especialidad)**.
4. Elija el **Piso** (o deje **Sin piso**).
5. Indique la **Capacidad de sala**.
6. Opcionalmente describa el **Equipamiento**.
7. Haga clic en **Crear Consultorio**, o en **Crear y otro** para registrar otro a continuación.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre del consultorio** | Sí | Por ejemplo, "Consultorio 5". Máximo 100 caracteres. |
| **Especialidad fija** | No | Lista de especialidades activas registradas en Recursos Humanos › Especialidades. |
| **Piso** | No | Lista de pisos registrados en [Pisos](../infraestructura-hospitalaria/pisos.md). |
| **Capacidad de sala** | Sí | Número entero, mínimo 1. Es la cantidad de pacientes que caben físicamente; **no** define los cupos de citas. |
| **Estado** (**Consultorio Activo**) | No | Encendido por defecto. |
| **Equipamiento** | No | Texto libre. Máximo 255 caracteres. |

!!! tip "Consejo"
    Fije una especialidad si el consultorio es de una sola disciplina: así el selector de médicos en Programación Médica mostrará solo a los pertinentes.

## Editar un consultorio

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos necesarios.
3. Haga clic en **Guardar Cambios**.

## Eliminar un consultorio

1. Haga clic en el icono de la papelera (**Eliminar**).
2. Confirme el mensaje "Eliminar el consultorio ...?".

!!! warning "Importante"
    No se puede eliminar un consultorio que tiene programaciones médicas activas. Si ya no se usa, desactívelo apagando **Consultorio Activo**.

## Dónde se usa

- Portal Hospital › Admisión › [Programacion Medica](../../hospital/admision/programacion-medica.md): la asignación de médicos y turnos a cada consultorio se hace allí, no en SIGARH.
- Un piso que tiene consultorios asociados no se puede eliminar en [Pisos](../infraestructura-hospitalaria/pisos.md).

## Validaciones y mensajes frecuentes

- "El nombre del consultorio es requerido" — Complete el nombre.
- "La capacidad debe ser al menos 1" — Ingrese un número igual o mayor que 1.
- "El piso indicado no existe en este hospital." — El piso elegido ya no existe. Recargue la página y elija otro.
- "No se puede eliminar: el consultorio tiene N programación(es) médica(s) activa(s)." — Primero finalice o reasigne esas programaciones en el Portal Hospital, o desactive el consultorio.
- "Error al cargar datos" — No se pudieron cargar las especialidades o los pisos. Recargue la página.
