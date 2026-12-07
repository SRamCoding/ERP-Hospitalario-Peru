# Tipos de Actividad

Clasifican las actividades complementarias del personal (por ejemplo, Actividad Complementaria, Formación Continua). Cada [actividad](actividades.md) puede pertenecer a un tipo.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Tipos de Actividad
**Permiso necesario:** submódulo *Tipos de Actividad* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Tipos de Actividad** («Tipos de actividad complementaria»).

- **Botón de cabecera**: **Nuevo Tipo**.
- **Tarjetas de resumen**: **Total Tipos**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar tipo por nombre o codigo...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Estado** y **Acciones** (Editar / Eliminar).

## Crear un tipo de actividad

1. Haga clic en **Nuevo Tipo**. Se abre **Crear Tipo de Actividad**.
2. Complete los campos. La sección **Vista Previa** muestra cómo se verá el registro.
3. Haga clic en **Crear Tipo**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Formacion Continua». Único en el hospital. |
| **Codigo** | No | Por ejemplo `ACT-001`. Se guarda en mayúsculas. |
| **Tipo Activo** | — | Estado. Los tipos inactivos no se pueden asignar. |

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Tipo Activo**.
3. Haga clic en **Guardar Cambios**.

Si el tipo ya está asignado a actividades, sus datos no pueden cambiarse.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si el tipo no se usa.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el tipo está en uso.
