# Pacientes

En esta pantalla se buscan, registran y corrigen los datos de los pacientes del hospital. Al registrar un paciente, el sistema crea también su historia clínica.

**Ruta de menú:** Portal Hospital › Admisión › Pacientes
**Permiso necesario:** módulo *Admisión* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Pacientes** (subtítulo *Gestión de pacientes del hospital*) tiene tres partes:

- **Cabecera:** botón **Nuevo Paciente**, que abre el formulario de registro.
- **Buscar pacientes:** un cuadro de texto (*DNI, Nro Historia, nombres o apellidos...*) con los botones **Limpiar** y **Buscar**.
- **Tabla de resultados:** al entrar se muestran **Todos los pacientes** del hospital, ordenados por apellido paterno, apellido materno y nombre. Cuando usted busca, el título cambia a **Resultados de búsqueda**. Junto al título se ve el total de pacientes encontrados.

| Columna | Qué muestra |
|---|---|
| **DNI** | Número de documento. Si el paciente no está identificado, muestra **NN**. |
| **Nro Historia** | Número de historia clínica. |
| **Nombre completo** | Nombres y apellidos, con un círculo de iniciales. |
| **Edad** | Edad en años, calculada a partir de la fecha de nacimiento. |
| **Seguro** | Tipo de seguro registrado en la ficha del paciente. |
| **Acciones** | Icono del ojo (**Ver paciente**) e icono del lápiz (**Editar paciente**). Los dos abren la ficha del paciente para consulta y edición. |

La tabla muestra 20 pacientes por página. Al pie verá *Página X de Y · N pacientes en total* y los botones **Anterior** y **Siguiente**.

## Buscar un paciente

1. Escriba en el cuadro de búsqueda el DNI, el número de historia clínica, un nombre o un apellido.
2. Pulse **Buscar** o la tecla Enter.
3. Para volver a ver la lista completa, pulse **Limpiar**.

La búsqueda encuentra coincidencias parciales en el documento, el primer nombre, los apellidos y el número de historia clínica. También encuentra números de historia **anteriores** del paciente (por ejemplo, si su historia cambió de número al corregir el DNI).

!!! tip "Consejo"
    Antes de registrar un paciente nuevo, búsquelo siempre por DNI y por apellidos. Así evita crear historias clínicas duplicadas.

Si no hay coincidencias, verá el mensaje **No se encontraron pacientes** y el botón **Limpiar búsqueda**.

## Registrar un paciente nuevo

1. Pulse **Nuevo Paciente**. Se abre la pantalla **Registrar Paciente**.
2. En **Tipo de Documento**, elija el tipo de documento.
3. Escriba el número en **N° Documento**.
4. Si el documento es un DNI, pulse **Buscar por DNI** para verificar si ya existe y autocompletar los nombres (vea [Buscar por DNI](#buscar-por-dni)).
5. Complete los **Datos del Paciente**. Los campos con asterisco (*) son obligatorios.
6. Complete la ubicación en las pestañas **Datos de Domicilio** y **Datos de Nacimiento**.
7. Revise la **Vista Previa** y el panel **Resumen** de la derecha.
8. Pulse **Registrar Paciente**.

Si todo es correcto, verá el mensaje *Paciente registrado correctamente: (nombre) (HC: número)*. Pocos segundos después el sistema vuelve a la lista de pacientes. Para salir sin guardar, pulse **Cancelar**.

### Datos de la Historia Clínica

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo de Documento** | Sí, salvo NN | **DNI**, **Carnet de Extranjería**, **Pasaporte** o **Partida de Nacimiento**. Por defecto: DNI. |
| **N° Documento** | Sí, salvo NN | Número del documento. |
| **No Identificado (NN)** | No | Márquelo cuando el paciente no puede ser identificado. Al marcarlo se borra y bloquea el número de documento. |
| **Nro Historia** | — | Opciones **Automática** y **Manual**. El registro manual todavía no está disponible: si elige **Manual** verá el aviso *El registro manual no está implementado — se generará automáticamente*. |

!!! info "Cómo se asigna el número de historia clínica"
    - Si el documento es un **DNI de 8 dígitos** y el paciente no es NN, el número de historia clínica es el **mismo número del DNI**.
    - En cualquier otro caso (Carnet de Extranjería, Pasaporte, Partida de Nacimiento, DNI incompleto o paciente NN), el sistema genera automáticamente un código que empieza con **HC-**.

### Datos del Paciente

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Apellido Paterno** | Sí | |
| **Apellido Materno** | Sí | |
| **Primer Nombre** | Sí | |
| **Segundo Nombre** | No | Otros nombres. |
| **Fecha de Nacimiento** | Sí | La edad se calcula automáticamente. |
| **Sexo** | Sí | **Masculino** o **Femenino**. |
| **Estado Civil** | No | **No se sabe**, **Soltero(a)**, **Casado(a)**, **Viudo(a)**, **Divorciado(a)**, **Conviviente**. |
| **Grado de Instrucción** | No | **Ninguno**, **Primaria**, **Secundaria**, **Técnica**, **Superior**. |
| **Etnia** | No | **No especifica**, **Mestizo**, **Indígena**, **Afrodescendiente**, **Blanco**, **Otro**. |
| **Idioma** | No | **Español** (por defecto), **Quechua**, **Aimara**, **Otro**. |
| **Ocupación** | No | **Otros no especificados**, **Estudiante**, **Empleado**, **Independiente**, **Desempleado**. |
| **Teléfono** | No | Debajo hay una casilla **WhatsApp** para indicar que el número tiene WhatsApp. |
| **Email** | No | Correo electrónico. |

### Datos de Domicilio

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Departamento** | No | Al elegirlo se cargan sus provincias. |
| **Provincia** | No | Se habilita después de elegir el departamento. Al elegirla se cargan sus distritos. |
| **Distrito** | No | Se habilita después de elegir la provincia. |
| **Centro Poblado** | No | Texto libre. |
| **País** | No | Por defecto: Perú. |
| **Dirección** | No | Dirección completa. |

### Datos de Nacimiento

La casilla **Igual que Domicilio** viene marcada. Mientras esté marcada, el sistema usa los mismos datos del domicilio (*Se usarán los mismos datos del domicilio.*). Si la desmarca, aparecen los campos **Departamento**, **Provincia**, **Distrito**, **Centro Poblado** y **País** del lugar de nacimiento, que funcionan igual que los del domicilio.

### Paneles de ayuda

A la derecha del formulario hay cuatro paneles:

- **Información:** recordatorios del formulario.
- **Resumen:** paciente, DNI, sexo, edad y teléfono que va escribiendo.
- **Consejo:** recomienda usar la búsqueda por DNI.
- **Estado del Formulario:** **Campos completos** (de 10) y si el paciente es **NN** o **Identificado**.

## Buscar por DNI

El botón **Buscar por DNI** ayuda a evitar duplicados y a escribir menos:

1. Escriba el DNI (8 dígitos) en **N° Documento**.
2. Pulse **Buscar por DNI**.
3. El sistema revisa primero si el documento **ya está registrado** en el hospital. Si es así, muestra *Ya existe un paciente registrado con este documento: (nombre)*. En ese caso no registre al paciente otra vez: búsquelo en la lista de pacientes.
4. Si no existe, el sistema consulta un servicio externo de DNI y, si encuentra datos, completa **Primer Nombre**, **Apellido Paterno** y **Apellido Materno**.
5. Revise los datos completados y llene el resto del formulario.

!!! note "Nota"
    Si el servicio externo de DNI no está disponible o no tiene datos de ese número, el sistema no muestra ningún error: simplemente no completa los campos. En ese caso escriba los datos a mano.

## Registrar un paciente no identificado (NN)

1. Marque la casilla **No Identificado (NN)**.
2. Deje vacío el número de documento (el campo queda bloqueado).
3. Complete los datos obligatorios con la información disponible.
4. Pulse **Registrar Paciente**.

El paciente aparecerá con **NN** en la columna **DNI** y su historia clínica tendrá un código **HC-** generado automáticamente.

## Consultar o editar un paciente

1. En la tabla, pulse el icono del ojo (**Ver paciente**) o el del lápiz (**Editar paciente**).
2. Se abre la pantalla **Editar Paciente**. El título muestra el nombre del paciente; debajo verá su documento, sexo y edad.
3. Corrija los datos necesarios.
4. Pulse **Guardar Cambios**. Verá el mensaje *Cambios guardados correctamente*.
5. Pulse **Cancelar** para volver a la lista.

El formulario de edición tiene estas secciones:

- **Identificación:** **Tipo de Documento**, **N° Documento** y **No Identificado (NN)**.
- **Datos Personales:** los mismos campos que en el registro.
- **Domicilio:** **Departamento**, **Provincia**, **Distrito**, **Centro Poblado**, **País** y **Dirección**.
- **Seguro:** **Tipo de Seguro** (por ejemplo, SIS, EsSalud, Particular) y **N° de Seguro**. Esta sección solo aparece al editar; el tipo de seguro es el que se muestra en la columna **Seguro** de la lista.

!!! warning "Importante"
    Si corrige el documento de un paciente (por ejemplo, completa su DNI o lo identifica después de haber sido NN), el número de historia clínica puede cambiar: pasa a ser el número del DNI. El número anterior se conserva y el paciente se puede seguir encontrando con él en la búsqueda. Los cambios se reflejan en todos los módulos.

## Validaciones y mensajes frecuentes

- "Ingresa al menos 2 caracteres" — En la búsqueda, escriba al menos dos letras o números.
- "Ingresa un DNI válido (8 dígitos)" — Al pulsar **Buscar por DNI** con menos de 8 dígitos.
- "Ya existe un paciente registrado con este documento: …" — El DNI ya pertenece a un paciente del hospital. Búsquelo en la lista en lugar de registrarlo de nuevo.
- "Ya existe un paciente con documento …" — Al guardar, el sistema detectó que el documento ya está registrado.
- "El documento o número de HC ya está registrado" — Otro paciente ya tiene ese documento o ese número de historia.
- "El número de HC ya pertenece a otro paciente" — Al editar, el nuevo DNI coincide con la historia clínica de otro paciente. Verifique el número.
- "El documento es obligatorio" — Escriba el número de documento o marque **No Identificado (NN)**.
- "El primer nombre es obligatorio", "El apellido paterno es obligatorio", "El apellido materno es obligatorio", "La fecha de nacimiento es obligatoria", "El sexo es obligatorio" — Complete el campo indicado. Al editar, los mensajes equivalentes dicen "… es requerido" o "… es requerida" debajo de cada campo.
- "Error al cargar departamentos" — No se pudo cargar la lista de departamentos. Recargue la página.

## Consejos

- Registre al paciente con su DNI siempre que sea posible: así el número de historia clínica coincide con el DNI y es más fácil de ubicar.
- Si necesita registrar un paciente rápidamente mientras agenda una cita, también puede hacerlo desde [Agendamiento](agendamiento.md) con el registro rápido.
