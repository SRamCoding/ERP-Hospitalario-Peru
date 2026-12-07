# Seguimiento Paciente

Permite consultar a los pacientes internados y registrar sus notas de evolución médica o de enfermería, con signos vitales.

**Ruta de menú:** Portal Hospital › Hospitalizacion › Seguimiento Paciente
(también: Portal Hospital › Seguimiento › Seguimiento)
**Permiso necesario:** módulo *Hospitalizacion* o módulo *Seguimiento* habilitado en su perfil.

## Vista general de la pantalla

- **Cabecera:** título **Hospitalización · Seguimiento Paciente** y botón **Actualizar**.
- **Búsqueda:** campo **Buscar paciente / N.° hospitalización** y botón **Buscar**. Esta pantalla muestra **solo pacientes en estado internado**.
- **Tabla:** **N.° hospitalización**, **Paciente**, **Cama**, **Origen**, **Ingreso**, **Estado** y **Acciones** (icono del ojo para ver la ficha).
- Paginación con **Anterior** y **Siguiente**.

Si su cuenta tiene rol de enfermera, solo verá la pestaña **Seguimiento Paciente**.

## Consultar la evolución de un paciente

1. Busque al paciente por nombre, DNI o número de hospitalización y haga clic en **Buscar**.
2. Haga clic en el icono del ojo (Ver).
3. En la ficha, la sección **Notas de evolución** muestra las notas de la más reciente a la más antigua. Cada nota indica tipo, autor, fecha y hora, el texto de evolución, el **Plan** (si lo hay) y los signos vitales registrados (pulso, temperatura, presión arterial y saturación de oxígeno).

## Registrar una nota de evolución

El formulario aparece al final de la sección **Notas de evolución** mientras el paciente siga internado.

1. Complete los campos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo** | Sí | **Médica** o **Enfermería**. Las cuentas de enfermería no ven este campo: sus notas siempre son de Enfermería. |
| **Pulso** | No | Entre 0 y 300. |
| **Temperatura °C** | No | Entre 25 y 45, admite un decimal. |
| **Sat. O2 %** | No | Entre 0 y 100. |
| **Evolución** | Sí | Texto de la evolución (hasta 8000 caracteres). |
| **Plan / indicaciones** | No | Indicaciones o plan de trabajo (hasta 4000 caracteres). |

2. Haga clic en **Agregar nota**. Verá "Nota agregada." y la nota aparecerá al inicio de la lista.

El sistema registra automáticamente como autor al empleado vinculado a su cuenta.

!!! note "Nota"
    Las notas no se pueden editar ni eliminar desde esta pantalla. Revise el texto antes de guardarlo.

## Validaciones y mensajes frecuentes

- "La cuenta debe estar vinculada a un empleado para registrar notas" — solicite al administrador que asocie su usuario a su ficha de empleado.
- "La cuenta de enfermería solo puede registrar notas de Enfermería".
- "No se pueden agregar notas a una hospitalización con alta" — el paciente ya fue dado de alta.
- Si un signo vital está fuera del rango permitido (por ejemplo, temperatura menor a 25 °C), el sistema no guarda la nota y muestra el error de validación.
