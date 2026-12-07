# Departamentos

Los departamentos organizan las grandes áreas del hospital (por ejemplo, Medicina Interna). Se usan para agrupar [servicios](servicios.md), [dependencias](dependencias.md) y personal.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Departamentos
**Permiso necesario:** submódulo *Departamentos* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Departamentos** («Departamentos del hospital»).

- **Botón de cabecera**: **Nuevo Departamento**.
- **Tarjetas de resumen**: **Total**, **Activos** e **Inactivos**.
- **Buscador**: «Buscar departamento...» (por nombre o código).
- **Filtros**: **Todos**, **Activos**, **Inactivos** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Estado** y **Acciones** (el icono del lápiz **Editar** y el de la papelera **Eliminar**).

## Crear un departamento

1. Haga clic en **Nuevo Departamento**. Se abre **Crear Departamento**.
2. Complete los campos de **Datos del Departamento**.
3. Haga clic en **Crear Departamento**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Medicina Interna». Único en el hospital. |
| **Codigo** | No | Código de referencia interna, por ejemplo `MED-INT`. Se guarda en mayúsculas. Único en el hospital. |
| **Departamento Activo** | — | Estado. Los departamentos inactivos no se pueden asignar. |
| **Descripcion** | No | Descripción del departamento. |

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**) del departamento.
2. Cambie los datos o el interruptor **Departamento Activo**.
3. Haga clic en **Guardar Cambios**.

Si el departamento ya está asignado a servicios u otros registros, solo podrá cambiar su **Descripcion**.

## Eliminar un departamento

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo se pueden eliminar departamentos que no se usan en ningún otro registro.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el departamento está en uso.
- "No puede eliminar un catálogo utilizado por otros registros" — el departamento está en uso.
