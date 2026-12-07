# Calendario Medico

Vista mensual de las programaciones médicas de Consulta Externa. Permite ver qué médicos atienden cada día, en qué horario y especialidad.

**Ruta de menú:** Portal Hospital › Consulta Externa › Calendario Medico
**Permiso necesario:** módulo *Consulta Externa* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Calendario Médico**. En la cabecera están:

- Las flechas izquierda y derecha para ir al mes anterior o siguiente.
- El nombre del mes y el año que se está viendo.
- El botón **Hoy**, que vuelve al mes actual y selecciona el día de hoy.

Debajo hay dos filtros: **Servicio** (o **Todos**) y **Especialidad** (o **Todas**). Al cambiarlos, el calendario se actualiza.

El calendario muestra la semana de **Lun** a **Dom**. Cada día con programaciones muestra un número con la cantidad de programaciones. El día de hoy aparece resaltado.

Al abrir la pantalla, el día de hoy queda seleccionado.

## Ver las programaciones de un día

1. Haga clic en el día deseado.
2. Debajo del calendario aparece **Programaciones del <fecha>** con la cantidad.
3. Cada programación muestra el médico, su estado (por ejemplo, activo), el horario, el turno y la especialidad o servicio.
4. Para ocultar la lista, vuelva a hacer clic en el mismo día.

Si no hay programaciones aparece *"No hay programaciones para este día con estos filtros."*

## Ver el detalle de una programación

1. Haga clic en una programación de la lista.
2. Se abre la ventana **Programación** con: **Médico**, **Especialidad**, **Servicio**, **Consultorio**, **Horario** (hora de inicio y fin, turno y minutos por paciente), **Modalidad**, **Tipo** y la descripción, si existe.
3. Haga clic en **Cerrar**, o en **Ir a Agendamiento** para separar citas en el módulo de Admisión.

!!! note "Nota"
    Esta pantalla es solo de consulta. Las programaciones se crean y modifican en el módulo correspondiente de programación médica.

## Validaciones y mensajes frecuentes

- *"No se pudo cargar el calendario"* — Error al consultar las programaciones. Cambie de mes o vuelva a abrir la pantalla.
