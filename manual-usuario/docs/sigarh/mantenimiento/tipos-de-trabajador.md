# Tipos de Trabajador

Clasifican al personal según su modalidad de contratación (por ejemplo, Nombrado, Contratado, CAS, Locación). Se usan en la ficha del empleado y, en algunos casos, para la creación de roles de turno.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Tipos de Trabajador
**Permiso necesario:** submódulo *Tipos de Trabajador* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Tipos de Trabajador** («Modalidades de contratacion del personal»).

- **Botón de cabecera**: **Nuevo Tipo**.
- **Tarjetas de resumen**: **Total Tipos**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar tipo por nombre o codigo...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Descripcion**, **Estado** y **Acciones** (Editar / Eliminar).

## Crear un tipo de trabajador

1. Haga clic en **Nuevo Tipo**. Se abre **Crear Tipo de Trabajador**.
2. Complete los campos.
3. Haga clic en **Crear Tipo**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Nombrado», «Contratado», «CAS». Único en el hospital. |
| **Codigo** | No | Por ejemplo `NOM`. Se guarda en mayúsculas. |
| **Tipo Activo** | — | Estado. Los tipos inactivos no se pueden asignar. |
| **Categoría de rol de turno** | No | Por defecto **No determina categoría (ej. Nombrado, CAS, Contrato)**. Opciones: **Médicos**, **Otros profesionales de la salud**, **Residentes**, **Técnicos y auxiliares**, **Internos**. |
| **Descripcion** | No | Descripción del tipo. |

!!! note "Categoría de rol de turno"
    «Marca esto solo si este tipo identifica por sí mismo una etapa de formación (Residentado, Internado). Al crear un rol de esa categoría, solo se podrá agregar personal con este tipo de trabajador.» Para modalidades de contratación comunes, deje **No determina categoría**.

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Tipo Activo**.
3. Haga clic en **Guardar Cambios**.

Si el tipo ya está asignado a empleados u otros registros, solo podrá cambiar su **Descripcion**.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si el tipo no se usa.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el tipo está en uso.
