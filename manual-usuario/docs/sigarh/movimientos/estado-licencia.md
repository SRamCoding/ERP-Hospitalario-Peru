# Estado Licencia

Consulta de las licencias tramitadas, con su estado y documentos. Desde la ficha de cada licencia se aprueba o rechaza.

**Ruta de menú:** Portal SIGARH › Movimientos › Estado Licencia
**Permiso necesario:** submódulo *Estado Licencia* del módulo *Movimientos* habilitado en su perfil. Este mismo permiso es el que permite aprobar, rechazar y editar licencias.

## Vista general de la pantalla

La pantalla **Estado de Licencias** («Consulta el resultado y los documentos de las licencias tramitadas») tiene:

- **Tarjetas de resumen**: **Total**, **Pendientes**, **Aprobadas** y **Días aprobados**. Si no pueden cargarse, verá «Resumen no disponible» con el enlace **Reintentar**.
- **Filtros**: **Todos**, **Pendientes**, **Aprobadas**, **Rechazadas**.
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Trámite** | Fecha de trámite. |
| **Empleado** | Nombre del trabajador. |
| **DNI** | Documento. |
| **Motivo** | Motivo de la licencia. |
| **Inicio – Fin** | Período. |
| **Días** | Días de la licencia. |
| **Estado** | Pendiente, Aprobado o Rechazado. |
| **Doc.** | Icono **Ver documento** si se adjuntó un documento sustentatorio. |
| **Acc.** | Icono del ojo (**Ver / Editar**). |

- Al pie, «Mostrando X de Y licencias» y el botón **Cargar más** cuando hay más resultados.
- El botón **Tramitar Licencia** en la cabecera, que abre [Tramitar Licencia](tramitar-licencia.md).

## Aprobar o rechazar una licencia

1. Haga clic en el icono del ojo (**Ver / Editar**) de la licencia.
2. La ficha muestra el nombre del trabajador y el subtítulo «Revisa el sustento y decide la solicitud».
3. En la sección **Resolución** verá el **Estado actual** y, si ya fue revisada, quién la revisó.
4. Si está pendiente:
    - Para **aprobar**, haga clic en **Aprobar**. La asistencia del período se marca automáticamente como **Justificado**.
    - Para **rechazar**, escriba el **Motivo del rechazo** (requerido) y haga clic en **Rechazar**.
5. Si la licencia fue rechazada, se muestra «Motivo del rechazo: ...».

El panel lateral muestra empleado, DNI, cargo, días, estado y **Tramitado por**.

## Editar los datos de una licencia

1. Abra la licencia con el icono del ojo.
2. En **Datos de la Licencia** modifique **Motivo**, **N° de documento**, **Fecha de trámite**, **Fecha inicio**, **Fecha fin**, **Documento sustentatorio (URL)** o **Detalle**.
3. Haga clic en **Guardar Cambios**.

Editar los datos no cambia el estado. Solo se pueden editar licencias **Pendientes**.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | Tramitada, en espera de revisión. | Editar, aprobar o rechazar. |
| **Aprobado** | Aceptada; la asistencia del período quedó como Justificado. | Solo consultar. |
| **Rechazado** | No aceptada; se conserva el registro con su motivo. | Solo consultar. |

## Validaciones y mensajes frecuentes

- «Indica el motivo del rechazo» — escriba el motivo antes de rechazar.
- «Las fechas son requeridas» / «La fecha de fin no puede ser anterior a la de inicio» — corrija el período.
- «La solicitud ya fue ...; no se puede editar» — la licencia ya fue decidida.
- «La solicitud ya fue ..., no puede volver a decidirse» — otra persona ya la decidió.
