# Registro de Triaje

Pantalla donde enfermería registra los signos vitales y medidas del paciente antes de que pase al consultorio. El triaje es obligatorio: sin él, el médico no puede iniciar la atención.

**Ruta de menú:** Portal Hospital › Consulta Externa › Registro de Triaje
**Permiso necesario:** módulo *Consulta Externa* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Panel de Triaje** (*Consulta Externa · Gestión de triaje de pacientes*) y tiene el botón **Refrescar** en la cabecera.

Indicadores:

| Indicador | Qué cuenta |
|---|---|
| **Total Citas** | Citas confirmadas que coinciden con los filtros. |
| **Pendientes de Triaje** | Citas que aún no tienen triaje. |
| **Triaje Completado** | Citas que ya tienen triaje. |
| **Especialidades** | Número de especialidades o servicios distintos en la lista. |

En **Filtros** puede elegir **Fecha**, **Especialidad** (o **Todas**) y **Servicio** (o **Todos**). Por defecto se muestra la fecha de hoy, o la fecha de la cita si llegó desde [Citas por Confirmar](citas-por-confirmar.md).

La tabla **Citas Confirmadas** solo muestra citas **confirmadas**, ordenadas por hora:

| Columna | Contenido |
|---|---|
| **HC** | Número de historia clínica. |
| **Paciente** | Nombre del paciente. |
| **Fte. Financ.** | Fuente de financiamiento de la cita. |
| **Especialidad / Servicio** | Especialidad o, si no tiene, servicio. |
| **Médico** | Médico programado. |
| **Hora** | Hora de inicio de la cita. |
| **Pasó Triaje** | **Pendiente** o **Completado**. |
| **Acción** | Icono del portapapeles (**Registrar Triaje**) o icono del ojo (**Ver Triaje**). |

!!! note "Nota"
    Si una cita no aparece, verifique que haya sido confirmada en [Citas por Confirmar](citas-por-confirmar.md) y que la fecha del filtro sea la de la cita.

## Registrar el triaje de un paciente

1. Ubique la cita con **Pasó Triaje** en **Pendiente**.
2. Haga clic en el icono del portapapeles (**Registrar Triaje**).
3. Se abre la pantalla **Registrar Triaje**. Revise el recuadro **Información del Paciente** (nombre, DNI, especialidad, hora y la etiqueta **Pendiente de Triaje**).
4. Complete los campos de **Signos Vitales y Medidas** (ver tabla).
5. Haga clic en **Guardar Triaje**.
6. Aparece *"Triaje registrado correctamente"* y, tras un momento, el sistema vuelve al panel en la fecha de la cita.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Pulso** | Sí | Valor medido. Referencia en pantalla: 60-100. |
| **Frecuencia Respiratoria** | Sí | Valor medido. Referencia en pantalla: 30-60. |
| **Temperatura (°C)** | Sí | Acepta un decimal. Debe ser mayor que cero. |
| **Peso (Kg)** | No | Peso en kilogramos. Si se registra, debe ser mayor que cero. |
| **Presión Arterial** | Sí | Dos casillas: **Sistólica** y **Diastólica**. |
| **Talla (cm)** | No | Talla en centímetros. Si se registra, debe ser mayor que cero. |
| **Frecuencia Cardiaca** | Sí | Valor medido. Referencia en pantalla: 80-205. |
| **Perímetro Cefálico (cm)** | No | En centímetros. |
| **Perímetro Abdominal (cm)** | No | En centímetros. |
| **SO₂ (%)** | No | Saturación de oxígeno, entre 0 y 100. |

Los valores de referencia que aparecen dentro de las casillas son solo orientativos. El sistema acepta cualquier valor real medido: *"Registra el valor medido; la interpretación depende de la edad y el contexto."*

Cuando ingresa **Peso (Kg)** y **Talla (cm)**, el sistema muestra el **IMC calculado** y una etiqueta: **Bajo peso** (menos de 18.5), **Normal** (18.5 a menos de 25), **Sobrepeso** (25 a menos de 30) u **Obesidad** (30 o más).

En el lado derecho verá los recuadros **Información**, **Resumen del Triaje** (paciente, DNI, especialidad, pulso, temperatura, peso/talla e IMC) y **Estado del Formulario**, que cuenta **Campos completos** (de 11) y **Campos obligatorios** (de 6).

Para salir sin guardar, haga clic en **Cancelar**.

## Ver o corregir un triaje registrado

1. Ubique la cita con **Pasó Triaje** en **Completado**.
2. Haga clic en el icono del ojo (**Ver Triaje**).
3. Se abre **Editar Triaje** con los valores guardados y la **Vista Previa** del IMC.
4. Corrija los valores necesarios y haga clic en **Guardar Cambios**.
5. Aparece *"Triaje actualizado correctamente"* y el sistema vuelve al panel.

!!! warning "Importante"
    El triaje solo se puede corregir mientras la cita está confirmada, es decir, antes de que el médico cierre la atención. Tampoco se puede dejar vacía una medición obligatoria.

## Validaciones y mensajes frecuentes

- *"Registra la medición realizada"* — Falta un campo obligatorio.
- *"Ingresa un número válido sin valores negativos"* — El valor no es un número o es negativo.
- *"La medición debe ser mayor que cero"* — Peso, talla, temperatura o perímetros con valor 0.
- *"La saturación debe estar entre 0 y 100 %"* — Revise el valor de **SO₂ (%)**.
- *"Solo se puede registrar triaje a una cita confirmada"* — La cita no está confirmada. Confírmela primero en [Citas por Confirmar](citas-por-confirmar.md).
- *"Esta cita ya tiene un triaje registrado"* — Use **Ver Triaje** para corregirlo en lugar de registrar otro.
- *"Solo puede editar el triaje mientras la cita está confirmada, antes de la atención médica."* — La atención ya se cerró; el triaje queda como parte del registro clínico.
- *"No se encontró la cita"* — La cita no existe o fue eliminada. Use **Volver al Panel**.
- *"No hay citas confirmadas"* — No hay citas confirmadas para los filtros elegidos.

## Consejos

!!! tip "Consejo"
    Registre siempre las mediciones reales, incluso si están alteradas. Los valores fuera de lo habitual ayudan al médico a priorizar la atención.
