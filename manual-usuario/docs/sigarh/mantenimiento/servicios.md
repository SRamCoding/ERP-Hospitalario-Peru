# Servicios

Muestra la estructura asistencial del hospital: sus **UPSS** (Unidades Productoras de Servicios de Salud), los **servicios** que funcionan en cada UPSS y las **especialidades** que atiende cada servicio. Esta estructura la comparten SIGARH, la programación de turnos y la atención en el Portal Hospital.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Servicios
**Permiso necesario:** submódulo *Servicios* del módulo *Mantenimiento*. Para crear, editar o habilitar UPSS, además, el permiso de acción **Administrar Mantenimiento**.

!!! info "Normativa"
    La lista de UPSS sigue la **NTS 021-MINSA/DGSP-V.03, Anexo 03**, como se indica al pie de la pantalla: «La cartera debe reflejar la capacidad real de la IPRESS.»

## Vista general de la pantalla

La pantalla se titula **UPSS y servicios** («Estructura asistencial del hospital según su categoría»).

- **Botón de cabecera**: **Nuevo servicio**.
- **Tarjetas de resumen**: **UPSS oficiales**, **UPSS habilitadas**, **Servicios** y **Vínculos con especialidades**.
- **Buscador**: «Buscar UPSS, servicio o especialidad...».
- **Filtros**: **Todas**, **Según nivel** (filtro inicial: las UPSS que corresponden a la categoría del hospital), **Habilitadas** y **No activas**. A la derecha se muestra la cantidad de UPSS.
- **Lista de UPSS**. Cada una muestra:
    - Su nombre y etiquetas: **Atención directa** o **Soporte**, y **Corresponde al nivel** si se recomienda para la categoría del hospital.
    - Su código y cuántos servicios tiene.
    - Un interruptor con el estado **Habilitada** o **No activa**.
- Al hacer clic en una UPSS (o en su flecha) se despliegan sus **servicios**. Cada servicio muestra su nombre (enlace para editarlo), su estado **Activo** / **Inactivo** y las especialidades que atiende (o «Sin especialidades vinculadas»).
- **Servicios pendientes de vincular**: al final aparecen los servicios que aún no están asociados a ninguna UPSS.

Cuando el hospital se crea, el sistema registra automáticamente las UPSS oficiales y sus servicios base, y habilita las que corresponden a la categoría del hospital.

## Habilitar o desactivar una UPSS

1. Ubique la UPSS (use **Todas** si no aparece en **Según nivel**).
2. Haga clic en su interruptor. El cambio se guarda de inmediato y el texto cambia a **Habilitada** o **No activa**.

## Crear un servicio

1. Haga clic en **Nuevo servicio**. Se abre **Crear Servicio** («Define un nuevo servicio del hospital»).
2. Complete los campos.
3. Marque las **UPSS donde funciona el servicio** y las **Especialidades atendidas**.
4. Haga clic en **Crear Servicio**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Por ejemplo «Emergencia», «Hospitalizacion». Único en el hospital. |
| **Codigo** | No | Por ejemplo `SRV-001`. Se guarda en mayúsculas. |
| **Departamento** | No | Departamento al que pertenece, o **Sin departamento**. |
| **Piso** | No | Piso donde funciona (de Infraestructura Hospitalaria), o **Sin piso**. |
| **Minutos por paciente (consulta externa)** | No | Entre 5 y 120. «Define cuántos cupos abre cada bloque de rol aprobado. Vacío = 15 min.» |
| **Servicio Activo** | — | Estado. Los servicios inactivos no se pueden asignar. |
| **Descripcion** | No | Descripción del servicio. |
| **UPSS donde funciona el servicio** | No | Casillas con las UPSS del hospital. |
| **Especialidades atendidas** | No | Casillas con las especialidades activas de [Recursos Humanos › Especialidades](../recursos-humanos/especialidades.md). |

## Editar un servicio

1. Despliegue la UPSS y haga clic en el nombre del servicio (o en él, dentro de **Servicios pendientes de vincular**).
2. Modifique los datos, las UPSS (**UPSS donde funciona**) o las **Especialidades atendidas**.
3. Haga clic en **Guardar Cambios**.

Si el servicio ya se usa en otros registros (por ejemplo, en dependencias), solo podrá cambiar su **Descripcion**, sus **UPSS** y sus **Especialidades atendidas**; los demás datos deben quedar como estaban.

## Validaciones y mensajes frecuentes

- "El nombre es requerido" — complete el **Nombre**.
- "Ya existe un registro con ese nombre" / "... con ese codigo" — use otro valor.
- "El catálogo ya está utilizado. Conserve el registro y cree una nueva versión" — el servicio está en uso.
- "No se pudo cargar la estructura" — use **Reintentar**.
