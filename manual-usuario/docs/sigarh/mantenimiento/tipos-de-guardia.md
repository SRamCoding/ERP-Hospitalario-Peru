# Tipos de Guardia

Clasifican las guardias según su modalidad y duración (por ejemplo, Guardia Ordinaria, Guardia Especializada). Son la base de los [Horarios de Guardia](horarios-de-guardia.md) y de las [Guardias Valorizadas](guardias-valorizadas.md).

**Ruta de menú:** Portal SIGARH › Mantenimiento › Tipos de Guardia
**Permiso necesario:** submódulo *Tipos de Guardia* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Tipos de Guardia** («Tipos de guardia del hospital»).

- **Botón de cabecera**: **Nuevo Tipo**.
- **Tarjetas de resumen**: **Total Tipos**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar tipo por nombre o codigo...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Horas**, **Laborable** (Si / No), **EPP** (Si / No), **Estado** y **Acciones** (Editar / Eliminar).

## Crear un tipo de guardia

1. Haga clic en **Nuevo Tipo**. Se abre **Crear Tipo de Guardia**.
2. Complete los campos.
3. Haga clic en **Crear Tipo**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Guardia Ordinaria». Único en el hospital. |
| **Codigo** | No | Por ejemplo `TG-001`. Se guarda en mayúsculas. |
| **Horas** | No | Duración estándar de la guardia, en horas enteras, de 1 a 24. Se usa para calcular la hora de fin en los horarios. |
| **Guardia Laborable** | Sí (por defecto **SI**) | **SI** si la guardia cuenta como tiempo laborable; **NO** en caso contrario. |
| **Requiere EPP** | Sí (por defecto **NO**) | **SI** si el personal requiere equipo de protección personal durante la guardia. |
| **Tipo Activo** | — | Estado. Los tipos inactivos no se pueden asignar. |
| **Descripcion** | No | Descripción del tipo de guardia. |

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Tipo Activo**.
3. Haga clic en **Guardar Cambios**.

Si el tipo ya se usa en horarios, tarifas u otros registros, solo podrá cambiar su **Descripcion**.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si el tipo no se usa.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- Si el sistema rechaza el campo **Horas**, revise que sea un número entero entre 1 y 24.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el tipo está en uso.

## Consejos

Defina una duración en horas coherente con la jornada real de la guardia: los horarios la usan para completar la hora de fin automáticamente.
