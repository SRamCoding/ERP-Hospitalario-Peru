# Grupos Ocupacionales

Agrupan al personal según su naturaleza ocupacional (por ejemplo, Profesional de la Salud, Técnico Asistencial, Auxiliar, Administrativo). Se usan en las [profesiones](profesiones.md), en las tarifas de [Guardias Valorizadas](guardias-valorizadas.md), en la creación de roles de turno y para restringir quién puede recibir un [Rol del Sistema](roles-del-sistema.md).

**Ruta de menú:** Portal SIGARH › Mantenimiento › Grupos Ocupacionales
**Permiso necesario:** submódulo *Grupos Ocupacionales* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Grupos Ocupacionales** («Grupos ocupacionales del personal»).

- **Botón de cabecera**: **Nuevo Grupo**.
- **Tarjetas de resumen**: **Total Grupos**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar grupo por nombre o codigo...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Descripcion**, **Estado** y **Acciones** (Editar / Eliminar).

## Crear un grupo ocupacional

1. Haga clic en **Nuevo Grupo**. Se abre **Crear Grupo Ocupacional**.
2. Complete los campos.
3. Haga clic en **Crear Grupo**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Profesional de la Salud». Único en el hospital. |
| **Codigo** | No | Por ejemplo `GO-001`. Se guarda en mayúsculas. |
| **Tipo de Grupo** | No | Clasificación del grupo, tomada del catálogo de tipos de grupo ocupacional de Infraestructura › Catalogos, o **Sin tipo**. |
| **Grupo Activo** | — | Estado. Los grupos inactivos no se pueden asignar. |
| **Categoría de rol de turno** | No | **Personal no clínico (no asignable a roles de turno)** (por defecto), **Médicos**, **Otros profesionales de la salud**, **Residentes**, **Técnicos y auxiliares** o **Internos**. |
| **Descripcion** | No | Descripción del grupo. |

!!! note "Categoría de rol de turno"
    «Define la profesión a efectos de Creación de Roles: solo el personal de este grupo podrá agregarse a un rol de esta categoría.»

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Grupo Activo**.
3. Haga clic en **Guardar Cambios**.

Si el grupo ya se usa en profesiones, empleados, tarifas u otros registros, solo podrá cambiar su **Descripcion**.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si el grupo no se usa.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- Si el sistema rechaza el **Tipo de Grupo**, elija uno de los tipos que ofrece la lista.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el grupo está en uso.

## Consejos

Use nombres alineados a la normativa de grupos ocupacionales del sector salud.
