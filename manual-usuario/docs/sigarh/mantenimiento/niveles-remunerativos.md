# Niveles Remunerativos

Define los niveles de remuneración del personal (por ejemplo, Nivel I, Nivel II). Se asignan en la ficha del empleado y pueden usarse para diferenciar las tarifas en [Guardias Valorizadas](guardias-valorizadas.md).

**Ruta de menú:** Portal SIGARH › Mantenimiento › Niveles Remunerativos
**Permiso necesario:** submódulo *Niveles Remunerativos* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Niveles Remunerativos** («Niveles de remuneracion del personal»).

- **Botón de cabecera**: **Nuevo Nivel**.
- **Tarjetas de resumen**: **Total**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar nivel...».
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Descripcion**, **Estado** y **Acciones** (Editar / Eliminar).

## Crear un nivel

1. Haga clic en **Nuevo Nivel**. Se abre **Crear Nivel Remunerativo**.
2. Complete los campos.
3. Haga clic en **Crear Nivel**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Nivel I». Único en el hospital. |
| **Codigo** | No | Por ejemplo `NR-001`. Se guarda en mayúsculas. |
| **Nivel Activo** | — | Estado. Los niveles inactivos no se pueden asignar. |
| **Descripcion** | No | Descripción del nivel. |

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Nivel Activo**.
3. Haga clic en **Guardar Cambios**.

Si el nivel ya está asignado a empleados o tarifas, solo podrá cambiar su **Descripcion**.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si el nivel no se usa.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el nivel está en uso.
