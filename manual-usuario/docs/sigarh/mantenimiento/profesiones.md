# Profesiones

Catálogo común de las profesiones del personal de salud y del grupo ocupacional al que pertenece cada una. Incluye un **catálogo base** (profesiones del D. Leg. 1153, técnicos y auxiliares asistenciales) y permite agregar profesiones propias del hospital.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Profesiones
**Permiso necesario:** submódulo *Profesiones* del módulo *Mantenimiento*. Para crear o editar, además, el permiso de acción **Administrar Mantenimiento**.

!!! info "Normativa"
    El catálogo base proviene del **D. Leg. 1153**. Como indica la pantalla, la clasificación administrativa es una configuración operativa: **no cambia la profesión del trabajador**.

## Vista general de la pantalla

La pantalla se titula **Profesiones** («Catalogo comun del personal de salud y su grupo ocupacional»).

- **Botón de cabecera**: **Nueva Profesion**.
- **Tarjetas de resumen**: **Total Profesiones**, **Activas** e **Inactivas**.
- **Buscador**: «Buscar profesion, codigo o grupo...».
- **Filtros**: **Todas**, **Activas**, **Inactivas** y **Limpiar**.
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Profesion** | Nombre y código. |
| **Grupo Ocupacional** | Grupo al que pertenece. |
| **Colegio Profesional** | Colegio, o «-». |
| **Origen** | **Catalogo base** o **Del hospital**. |
| **Estado** | **Activa** o **Inactiva**. |
| **Acciones** | El icono del lápiz: **Configurar** (catálogo base) o **Editar** (del hospital). |

Las profesiones no se eliminan desde esta pantalla: se desactivan.

## Crear una profesión del hospital

1. Haga clic en **Nueva Profesion**. Se abre **Crear Profesion** («Registra una profesion propia del hospital»).
2. Complete los campos.
3. Haga clic en **Crear Profesion**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Ingeniero Biomedico». Único en el hospital. |
| **Codigo interno** | Sí | Por ejemplo `ING-BIO`. Hasta 20 caracteres. Se guarda en mayúsculas. |
| **Grupo Ocupacional** | Sí | Un [grupo ocupacional](grupos-ocupacionales.md) activo. |
| **Colegio Profesional** | No | Por ejemplo «Colegio Medico del Peru». |
| **Categoria para Roles de Turno** | No | **Personal administrativo** (por defecto), **Medicos**, **Otros profesionales de salud** o **Tecnicos y auxiliares**. «Determina en que categoria aparece al crear roles de turno.» |
| **Profesion Activa** | — | Estado. Las profesiones inactivas no se pueden asignar. |

## Configurar una profesión del catálogo base

1. Haga clic en el icono del lápiz (**Configurar**). La pantalla indica: «Esta profesion viene del catalogo base (D. Leg. 1153). Sus datos no se pueden editar; solo puedes activarla o desactivarla para este hospital.»
2. Encienda o apague **Profesion Activa**.
3. Haga clic en **Guardar Cambios**.

## Editar una profesión del hospital

1. Haga clic en el icono del lápiz (**Editar**).
2. Modifique los datos o el estado.
3. Haga clic en **Guardar Cambios**.

Si la profesión ya está asignada a empleados u otros registros, sus datos no pueden cambiarse. Desactivar una profesión no elimina el historial de los empleados que ya la tienen asignada.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" / "El codigo es requerido" / "El grupo ocupacional es requerido" — complete el campo indicado.
- "Las profesiones base conservan su denominacion y clasificacion; puedes desactivarlas." — en el catálogo base solo se cambia el estado.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — la profesión está en uso.

!!! note "Profesiones y cuentas médicas"
    Para crear una cuenta hospitalaria de tipo **Médico**, el empleado vinculado debe tener la profesión **Médico Cirujano**; para **Enfermería**, la profesión **Enfermería**. Vea [Usuarios](usuarios.md#cuando-vincular-un-empleado).
