# Actividades

Las actividades definen qué hace el personal en su rol de turno (por ejemplo, Docencia, Consulta Externa). Aparecen tal cual en la programación de roles de turno.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Actividades
**Permiso necesario:** submódulo *Actividades* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Actividades** («Actividades especificas complementarias»).

- **Botón de cabecera**: **Nueva Actividad**.
- **Tarjetas de resumen**: **Total Actividades**, **Activas** e **Inactivas**.
- **Buscador**: «Buscar actividad por nombre o codigo...».
- **Filtros**: **Todas**, **Activas**, **Inactivas** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Tipo de Actividad**, **Consultorio** (Si / No), **Estado** y **Acciones** (Editar / Eliminar).

## Crear una actividad

1. Haga clic en **Nueva Actividad**. Se abre **Crear Actividad**.
2. Complete los campos.
3. Haga clic en **Crear Actividad**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Docencia», «Consulta Externa». Único en el hospital. |
| **Codigo** | No | Por ejemplo `ACT-001`. Se guarda en mayúsculas. |
| **Tipo de Actividad** | No | Un [tipo de actividad](tipos-de-actividad.md) activo, o **Sin tipo**. |
| **Requiere Consultorio** | No (apagado por defecto) | «Actívalo si la actividad se atiende en un consultorio (los días se configuran en Consultorios). Déjalo apagado para Guardia, Retén o Sin Actividad.» |
| **Actividad Activa** | — | Estado. Las actividades inactivas no se pueden asignar. |

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Actividad Activa**.
3. Haga clic en **Guardar Cambios**.

Si la actividad ya se usa en roles de turno u otros registros, sus datos no pueden cambiarse.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si la actividad no se usa.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — la actividad está en uso.

## Consejos

Use nombres claros que identifiquen la actividad tal como aparecerá en la programación de roles.
