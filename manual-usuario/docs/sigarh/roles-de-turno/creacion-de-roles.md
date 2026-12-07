# Creacion de Roles

Pantallas para elaborar el rol de turno mensual de un servicio: se crea la cabecera (departamento, servicio y período), se agrega el personal, se asignan actividades y turnos, y se envía a revisión.

**Ruta de menú:** Portal SIGARH › Creacion de Roles › *categoría de personal* › *modalidad* (por ejemplo, Creacion de Roles › Prof. Salud - Médicos › Rol Ordinario)
**Permiso necesario:** módulo *Creacion de Roles* con la categoría de personal correspondiente habilitada en su perfil.

Las categorías y modalidades disponibles se describen en [Roles de Turno](index.md#categorias-de-personal-y-modalidades). Si una categoría tiene una sola modalidad (por ejemplo, **Internos de Medicina** › **Rol de Turnos**), el sistema entra directamente a ella.

## Vista general: lista de roles de una modalidad

Al elegir una modalidad se abre la pantalla **Creación de Roles**, con el nombre de la categoría y la modalidad como subtítulo (por ejemplo, «Prof. Salud - Médicos · Rol Ordinario»).

La tabla muestra los roles de esa modalidad que están en **Borrador** o **Rechazado**:

| Columna | Contenido |
|---|---|
| **Servicio** | Servicio del rol. |
| **Departamento** | Departamento del servicio. |
| **Período** | Mes y año (por ejemplo, «Marzo 2026»). |
| **Personal** | Número de empleados en el rol. |
| **Activid.** | Número de actividades asignadas. |
| **Estado** | **Borrador** o **Rechazado**; si fue rechazado, debajo aparece el motivo. |
| **Acciones** | Icono del lápiz (**Abrir**) e icono de la papelera (**Eliminar**). |

Al pie: «N rol(es) en borrador o rechazados». En la cabecera está el botón **Nuevo Rol**.

!!! note "Nota"
    Los roles enviados (**Pendiente**) y aprobados no aparecen en esta lista: se ven en [Bandeja de Roles](bandeja-de-roles.md) y [Roles Aprobados](roles-aprobados.md).

## Crear un rol

1. Haga clic en **Nuevo Rol**. Se abre la pantalla **Nuevo Rol**, sección **Datos generales del rol**.
2. Complete los datos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Departamento** | Sí | Solo departamentos activos. Al cambiarlo se limpia el servicio. |
| **Servicio** | Sí | Solo servicios activos del departamento elegido. Determina qué personal se ofrece para agregar. |
| **Mes de cobertura** | Sí | Mes del rol. Por defecto, el mes actual. |
| **Año** | Sí | Año del rol. Por defecto, el año actual. |

3. Haga clic en **Crear y continuar**. El rol se crea en estado **Borrador** y se abre su pantalla de programación.

Si no hay departamentos o servicios configurados, verá el aviso «Falta configurar la estructura asistencial.» con los enlaces **Configurar departamentos** y **Configurar servicios**, y el botón de creación quedará deshabilitado.

!!! warning "Importante"
    En la modalidad **Prof. Salud - Médicos › Rol Ordinario** no se permite más de un rol por departamento, servicio y período (salvo que el anterior haya sido rechazado).

## Armar la programación del rol

La pantalla del rol muestra como título el nombre del servicio y, debajo, la modalidad. Arriba a la derecha se ven la etiqueta del estado y el botón **Enviar a revisión**.

**Contenido de la pantalla:**

- **Ámbito**: **Departamento**, **Servicio** y **Período de cobertura**.
- **Progreso**: contadores de **Personal**, **Actividades** y **Turnos**, una barra con el porcentaje completado y, si falta algo, «N empleado(s) sin programación completa».
- **Personal del rol**: una tarjeta por empleado, con sus actividades y turnos. Los empleados con programación incompleta se resaltan con un borde de color.
- **Panel lateral**:
    - **Pasos**: Ámbito y período definidos · Personal agregado · Actividades asignadas · Turnos definidos · Enviado a revisión (cada paso cumplido se marca con un visto).
    - **Resumen**: Modalidad, Período, Estado y **Creado por**.

Solo se puede modificar la programación mientras el rol esté en **Borrador** o **Rechazado**.

### 1. Agregar personal

1. Haga clic en **Agregar personal**.
2. En la ventana **Agregar personal** («Empleados del servicio seleccionado»), busque por nombre o DNI.
3. Marque uno o varios empleados (puede usar **Seleccionar todos**).
4. Haga clic en **Agregar al rol**.

Solo se ofrecen empleados **activos** del servicio del rol que correspondan a la categoría de personal del rol. La categoría de cada empleado se determina por su tipo de trabajador, grupo ocupacional o profesión.

Para quitar a un empleado, haga clic en el icono de la papelera de su tarjeta y confirme «¿Quitar a este empleado del rol?».

### 2. Asignar actividades

1. En la tarjeta del empleado, haga clic en **Actividades**.
2. En la ventana **Agregar actividades**, busque y marque una o varias actividades (solo actividades activas). Las que requieren consultorio llevan la etiqueta **Consultorio**.
3. Haga clic en **Agregar**.

Para quitar una actividad, haga clic en el icono de aspa (**Quitar actividad**).

### 3. Definir turnos

1. Dentro de la actividad, haga clic en **Turno**.
2. En la ventana **Agregar turno**:
    1. Elija el **Turno / Guardia** (obligatorio). La hora de inicio y de término se toman del horario seleccionado.
    2. Marque los **Días de atención** (Dom, Lun, Mar, Mié, Jue, Vie, Sáb).
3. Haga clic en **Agregar turno**.

Cada turno se muestra con su horario, sus horas y sus días. Para quitarlo, haga clic en su icono de aspa.

!!! note "Nota"
    Si la actividad requiere consultorio, el consultorio no se elige aquí: se asigna en la agenda de Consulta Externa del Portal Hospital.

## Revisar el diagnóstico

Mientras el rol es editable, el sistema revisa la programación y muestra dos tipos de avisos encima del contenido:

- **Problemas** (en rojo): «N problema(s) que impiden generar cupos en App Hospitalario». Impiden enviar y aprobar el rol.
- **Advertencias** (en ámbar): solo informan.

Revisiones que realiza el sistema:

- El rol tiene al menos un empleado; cada empleado tiene actividades y cada actividad tiene turnos.
- Empleados, actividades y horarios están activos.
- Los turnos de actividades asistenciales (y todos los de médicos) tienen horario y días.
- Los turnos caen dentro de la vigencia laboral del trabajador (entre su fecha de ingreso y su fecha de cese).
- Un mismo trabajador no tiene turnos que se solapen en día y horario, ni dentro del rol ni con la programación ya aprobada de otros roles.
- Para médicos con actividades asistenciales: una especialidad activa compatible con el servicio, marcada como **Validado**.
- Para médicos: la ficha completa (profesión, tipo de trabajador, nivel, grupo ocupacional, servicio, colegiatura con habilitación verificada, fecha de ingreso, vínculo laboral, jornada mensual y su sustento) y los límites de jornada.

!!! info "Normativa"
    Para los roles de médicos, el sistema controla las horas ordinarias frente a la jornada documentada en la ficha, el máximo de 60 horas de guardia ordinaria mensual, la consulta externa de hasta cuatro horas continuas, las guardias de hasta doce horas y el descanso postguardia. Estos controles se basan en la jornada registrada por RR. HH. (ver la nota normativa de [Empleados](../recursos-humanos/empleados.md)).

## Enviar el rol a revisión

1. Verifique que cada empleado tenga al menos una actividad y cada actividad al menos un turno, y que no haya problemas en el diagnóstico. Si falta algo, el botón **Enviar a revisión** está deshabilitado (al pasar el cursor se explica el motivo).
2. Haga clic en **Enviar a revisión**.
3. Confirme el mensaje «¿Enviar el rol a revisión? Ya no podrás editarlo salvo que sea rechazado.».

El rol pasa a **Pendiente**, sale de esta lista y aparece en la [Bandeja de Roles](bandeja-de-roles.md).

## Corregir un rol rechazado

1. En la lista, ubique el rol con estado **Rechazado** (el motivo aparece debajo del estado).
2. Ábralo con el icono del lápiz. Arriba verá «Rol rechazado.» y el motivo.
3. Corrija la programación según lo indicado.
4. Haga clic en **Enviar a revisión** nuevamente.

## Eliminar un rol

Solo se pueden eliminar roles en **Borrador** o **Rechazado**. Haga clic en el icono de la papelera y confirme «¿Eliminar este rol en borrador?».

## Validaciones y mensajes frecuentes

- «El departamento es requerido» / «El servicio es requerido» — complete la cabecera.
- «El servicio seleccionado no pertenece al departamento.» — elija un servicio del departamento.
- «Ya existe un rol médico ordinario para ese departamento, servicio y período.» — use el rol existente.
- «No corresponden a la categoría '...' de este rol: ... Revisa su tipo de trabajador o grupo ocupacional en Mantenimiento.» — el empleado pertenece a otra categoría de personal.
- «... ya pertenece a otro rol ordinario de este servicio para MM/AAAA.» — un trabajador no puede estar en dos roles ordinarios del mismo servicio y período.
- «Solo se puede modificar la programación de roles en borrador o rechazados.» — el rol ya fue enviado.
- «Corrige los errores del diagnóstico antes de enviar.» / «No se puede enviar el rol: ...» — resuelva los problemas listados.
- «No tiene permiso para esta categoría de personal.» — su perfil no tiene esa categoría.
