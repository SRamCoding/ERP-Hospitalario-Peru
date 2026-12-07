# Lista Espera

En esta pantalla se anotan los pacientes que necesitan una cita en un servicio o especialidad pero que aún no tienen cupo. Cuando se consigue el cupo, el registro se marca como atendido y puede enlazarse con la cita agendada.

**Ruta de menú:** Portal Hospital › Admisión › Lista Espera
**Permiso necesario:** módulo *Admisión* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Lista de Espera**. En la cabecera está el botón **Registrar**.

**Filtros:**

| Filtro | Descripción |
|---|---|
| **Estado** | **Pendiente** (por defecto), **Atendido** o **Cancelado**. La lista se actualiza al cambiarlo. |
| **Buscar (nombre, DNI)** | Primer nombre, apellido paterno o DNI del paciente. |

Pulse **Buscar** para aplicar el texto de búsqueda.

**Tabla:** el título indica cuántos registros hay. Los registros **urgentes** aparecen primero y, dentro de cada prioridad, los más antiguos primero.

| Columna | Qué muestra |
|---|---|
| **Prioridad** | **normal** o **urgente** (resaltado en rojo). |
| **Paciente** | Nombre y, entre paréntesis, el DNI (o **NN**). |
| **Servicio/Especialidad** | Servicio o especialidad solicitada. |
| **Motivo** | Motivo anotado (recortado si es largo). |
| **Registrado** | Fecha y hora del registro. |
| Acciones | En registros pendientes: icono de visto (**Atender**) e icono de X (**Cancelar**). En los demás, la etiqueta **atendido** o **cancelado**. |

Si no hay registros, verá *Sin registros.*

## Registrar un paciente en la lista de espera

El paciente debe estar registrado previamente en [Pacientes](pacientes.md).

1. Pulse **Registrar**. Se abre la ventana **Registrar en Lista de Espera**.
2. Escriba el DNI en **DNI del paciente** y pulse **Buscar** (o Enter).
3. Si el paciente existe, verá una marca de verificación con su nombre.
4. Elija el **Servicio** y/o la **Especialidad**.
5. Elija la **Prioridad**.
6. Escriba el **Motivo**, si lo desea.
7. Pulse **Registrar**. El botón solo se habilita cuando se encontró al paciente.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **DNI del paciente** | Sí | El paciente debe existir en el hospital. |
| **Servicio** | Sí, al menos uno de los dos | Servicio solicitado. |
| **Especialidad** | Sí, al menos uno de los dos | Especialidad solicitada. |
| **Prioridad** | Sí | **Normal** (por defecto) o **Urgente**. |
| **Motivo** | No | Texto libre, hasta 2000 caracteres. |

## Marcar un registro como atendido

Hágalo cuando el paciente ya obtuvo su cita.

1. Primero agende la cita en [Agendamiento](agendamiento.md).
2. En la lista de espera, pulse el icono de visto (**Atender**) en el registro.
3. Se abre la ventana **Atender: (nombre del paciente)**.
4. En **Cita (opcional)**, elija la cita del paciente para enlazarla, o deje **Sin enlazar cita**. La lista muestra las citas del paciente en estado **Separada** (fecha de registro · hora · estado).
5. Pulse **Marcar Atendido**.

El registro pasa a **atendido** y desaparece de la vista de pendientes.

!!! note "Nota"
    Como indica la ventana: *Si ya se agendó una cita desde Agendamiento para este paciente, selecciónala para enlazarla. También puedes marcar como atendido sin enlazar ninguna.* Los pacientes NN no tienen DNI, por eso para ellos la lista de citas aparece vacía.

## Cancelar un registro

1. Pulse el icono de X (**Cancelar**) en el registro pendiente.
2. El registro pasa a **cancelado** de inmediato (no se pide confirmación).

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Pendiente** | El paciente espera un cupo. | Atender o cancelar. |
| **Atendido** | El paciente obtuvo su cita (enlazada o no). | Solo consultar. |
| **Cancelado** | El registro se anuló. | Solo consultar. |

## Validaciones y mensajes frecuentes

- "Paciente no encontrado. Regístralo primero en Pacientes." — El DNI no está registrado. Regístrelo en [Pacientes](pacientes.md) y vuelva a buscarlo.
- Mensaje de que debe indicar al menos un servicio o una especialidad — Elija un **Servicio** o una **Especialidad** antes de pulsar **Registrar**.
- "Este registro ya fue resuelto" — Otro usuario ya lo atendió o canceló. Actualice la lista.
- "La cita indicada no existe o no pertenece a este paciente" — Elija otra cita o marque **Sin enlazar cita**.
- "Registro de lista de espera no encontrado" — El registro ya no existe. Actualice la lista.
