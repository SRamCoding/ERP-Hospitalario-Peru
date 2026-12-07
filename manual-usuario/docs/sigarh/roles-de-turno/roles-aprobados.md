# Roles Aprobados

Consulta de la programación de turnos ya autorizada. Desde el detalle de un rol aprobado se puede solicitar la incorporación de un trabajador.

**Ruta de menú:** Portal SIGARH › Roles Aprobados › Roles Aprobados
**Permiso necesario:** submódulo *Roles Aprobados* del módulo *Roles Aprobados* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Roles Aprobados** («Programación autorizada») tiene:

- **Filtros**: categoría (**Todas las categorías**), modalidad (**Todas las modalidades**, se habilita al elegir una categoría), **Año** y **Mes**.
- **Contador**: «N aprobados».
- **Tabla** con las columnas **Modalidad**, **Servicio**, **Período**, **Personal**, **Aprobado por**, **Fecha aprob.** y el icono del ojo (**Ver**).

Si no hay roles, verá «No hay roles aprobados».

## Consultar un rol aprobado

1. Haga clic en el icono del ojo (**Ver**).
2. La pantalla muestra el nombre del servicio y «Programación autorizada», con el mismo detalle que en la revisión del rol:
    - **Modalidad**, **Departamento**, **Servicio**, **Período**, **Personal**, **Actividades**, **Turnos**.
    - **Creado por**, **Enviado**, **Revisado por** y **Fecha revisión**.
    - Cada empleado con sus actividades y turnos (horario, horas y días).
    - Si el rol incluye guardias, la sección plegable **Guardias programadas: S/ ...** con la estimación de valor por empleado y fecha.

## Solicitar la incorporación de un trabajador

Un rol aprobado no se edita directamente. Para agregar a alguien:

1. En el detalle del rol, haga clic en **Solicitar incorporación**.
2. Se abre la ventana **Solicitud de incorporación de personal** («Se enviará a Roles Pendientes → Solicitudes de Modificación»).
3. En **Empleado a agregar**, haga clic en **Seleccionar empleado**, busque por nombre o DNI, elija al trabajador y haga clic en **Elegir**.
4. Escriba el **Motivo de la modificación** (obligatorio, mínimo 5 caracteres).
5. Opcionalmente, arme la **Programación propuesta**:
    1. Haga clic en **Actividad** y elija la actividad.
    2. Dentro de la actividad, haga clic en **Turno**, elija el horario y marque los días (Dom a Sáb).
    3. Repita para más actividades o turnos. Use el icono de aspa para quitar una actividad o un turno.
6. Haga clic en **Enviar solicitud**. El botón se habilita cuando hay empleado y motivo.

La solicitud queda **Pendiente** y el sistema lo lleva a [Solicitudes de Modificacion](solicitudes-de-modificacion.md). Se genera una notificación para su revisión.

!!! note "Nota"
    Solo se guardan las actividades que tengan una actividad elegida y los turnos que tengan un horario elegido. Al aprobarse la solicitud, el sistema verifica que la incorporación no genere problemas en la programación.

## Validaciones y mensajes frecuentes

- «Selecciona un empleado» — elija al trabajador.
- «El motivo es obligatorio» — escriba al menos 5 caracteres.
- «Solo se pueden solicitar modificaciones sobre roles aprobados.» — el rol ya no está aprobado.
- «El empleado no existe.» — elija un empleado registrado.
