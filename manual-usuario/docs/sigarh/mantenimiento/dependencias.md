# Dependencias

Las dependencias son las unidades organizativas del hospital (por ejemplo, la Unidad de Recursos Humanos). Se clasifican en administrativas o asistenciales y pueden asociarse a un [departamento](departamentos.md) y a un [servicio](servicios.md).

**Ruta de menú:** Portal SIGARH › Mantenimiento › Dependencias
**Permiso necesario:** submódulo *Dependencias* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

## Vista general de la pantalla

La pantalla se titula **Dependencias** («Dependencias organizacionales del hospital»).

- **Botón de cabecera**: **Nueva Dependencia**.
- **Tarjetas de resumen**: **Total Dependencias**, **Activas** e **Inactivas**.
- **Buscador**: «Buscar dependencia por nombre o codigo...».
- **Filtros**: **Todas**, **Activas**, **Inactivas** y **Limpiar**.
- **Tabla** con las columnas **Nombre**, **Codigo**, **Clasificacion**, **Departamento**, **Servicio**, **Estado** y **Acciones** (Editar / Eliminar).

## Crear una dependencia

1. Haga clic en **Nueva Dependencia**. Se abre **Crear Dependencia**.
2. Complete los campos. Elija primero el **Departamento** y luego el **Servicio**.
3. Haga clic en **Crear Dependencia**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Unidad de Recursos Humanos». Único en el hospital. |
| **Codigo** | No | Por ejemplo `DEP-001`. Se guarda en mayúsculas. |
| **Clasificacion** | Sí (por defecto **Administrativa**) | **Administrativa** o **Asistencial**. |
| **Departamento** | No | Departamento activo, o **Sin departamento**. |
| **Servicio** | No | Solo muestra los servicios del departamento elegido. Está deshabilitado hasta que elija un departamento («Selecciona primero un departamento»). |
| **Dependencia Activa** | — | Estado. Las dependencias inactivas no se pueden asignar. |

## Editar, activar o desactivar

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos o el interruptor **Dependencia Activa**.
3. Haga clic en **Guardar Cambios**.

Si la dependencia ya se usa en otros registros, sus datos no pueden cambiarse.

## Eliminar

Haga clic en el icono de la papelera (**Eliminar**) y confirme. Solo es posible si la dependencia no se usa en otros registros.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "El servicio no pertenece al departamento seleccionado" — elija un servicio de ese departamento.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "Error al cargar datos" — no se pudieron cargar departamentos o servicios; vuelva a abrir la pantalla.
