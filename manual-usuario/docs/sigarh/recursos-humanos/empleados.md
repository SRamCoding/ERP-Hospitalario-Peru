# Empleados

Registro del personal del hospital. Cada empleado tiene una ficha (legajo) con sus datos personales, su clasificación laboral, sus especialidades, sus datos bancarios y su domicilio. Esta ficha es la base que usan la asistencia, los movimientos y los roles de turno.

**Ruta de menú:** Portal SIGARH › Recursos Humanos › Empleados
**Permiso necesario:** submódulo *Empleados* del módulo *Recursos Humanos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Empleados** («Personal registrado en el hospital») muestra:

- **Tarjetas de resumen**: **Total**, **Activos**, **Inactivos** y **Antigüedad media**.
- **Buscador** «Buscar por nombre, DNI o cargo...».
- **Filtros rápidos**: **Todos**, **Activos**, **Inactivos** (cada uno con su contador).
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Empleado** | Nombre completo y correo. |
| **DNI** | Documento del trabajador. |
| **Cargo** | Cargo laboral. |
| **Modalidad** | Nombrado, CAS, Contrato, SNP o Tercero. |
| **Antigüedad** | Tiempo transcurrido desde la fecha de ingreso. |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | El icono del lápiz (**Editar**) abre la ficha; el icono de la papelera (**Eliminar**) borra el registro. |

En la cabecera está el botón **Nuevo Empleado**.

## Registrar un empleado nuevo

El registro se hace con un asistente de cinco pasos: **Datos Personales**, **Datos Laborales**, **Especialidades**, **Datos Bancarios** y **Ubicación**. En la parte superior verá «Paso X de 5» y la barra de pasos; puede volver a un paso ya completado haciendo clic sobre él. A la derecha, un panel de resumen muestra el **Progreso** (en %), el nombre, DNI, cargo, modalidad, estado y número de especialidades.

1. Haga clic en **Nuevo Empleado**. Se abre la pantalla **Registrar Empleado**.
2. Complete el paso **Datos Personales** (ver abajo) y haga clic en **Siguiente**.
3. Complete el paso **Datos Laborales** y haga clic en **Siguiente**.
4. Si el empleado es médico, agregue sus especialidades en el paso **Especialidades**. Haga clic en **Siguiente**.
5. Complete, si corresponde, **Datos Bancarios** y haga clic en **Siguiente**.
6. Complete **Ubicación** y haga clic en **Crear Empleado**.
7. Si todo es correcto, el sistema vuelve a la lista de empleados.

El botón **Siguiente** solo avanza si los campos obligatorios del paso son válidos; de lo contrario muestra «Completa los campos requeridos de este paso.» y marca en rojo los campos con error. Para salir sin guardar use **Cancelar**.

### Paso 1: Datos Personales (Identificación Personal)

**Consultar el DNI en RENIEC**

1. Escriba los 8 dígitos del **DNI**. El sistema verifica automáticamente si ese DNI ya está registrado en el hospital: verá «Verificando disponibilidad...» y luego «DNI disponible» o el error «Ya existe un empleado registrado con el DNI ...».
2. Haga clic en **Consultar DNI (RENIEC)**. Si el DNI se encuentra, los campos **Nombres**, **Apellido Paterno** y **Apellido Materno** se llenan solos y quedan bloqueados, con el mensaje «Datos traídos del servicio de identidad. Verifícalos.».
3. Si el DNI no figura en el servicio o el servicio no responde, active el interruptor **Registro manual (el empleado no figura en el servicio de DNI)** y escriba los nombres a mano. Con el registro manual activo, el botón de consulta queda deshabilitado.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **DNI** | Sí | 8 dígitos numéricos. Es único por hospital y no podrá modificarse después. |
| **Nombres** | Sí | Mínimo 2 caracteres. Solo letras, espacios, guiones y apóstrofos. |
| **Apellido Paterno** | Sí | Mismas reglas que Nombres. |
| **Apellido Materno** | Sí | Mismas reglas que Nombres. |
| **Fecha de Nacimiento** | Sí | Debe ser anterior a hoy. El empleado debe ser mayor de edad (y no superar 80 años). |
| **Sexo** | Sí | Masculino o Femenino. |
| **Estado Civil** | Sí | Soltero(a), Casado(a), Divorciado(a), Viudo(a) o Conviviente. |
| **Grupo Sanguíneo** | No | A+, A-, B+, B-, AB+, AB-, O+, O-. La pantalla lo marca con asterisco, pero permite avanzar sin él. |
| **Celular** | Sí | 9 dígitos. |
| **Teléfono Fijo** | No | Teléfono adicional. |
| **Correo Electrónico** | Sí | Formato de correo válido. No puede repetirse entre empleados del hospital. |
| **Empleado Activo** | — | Interruptor. Viene encendido. Solo los empleados activos aparecen en los selectores del sistema. |

### Paso 2: Datos Laborales (Clasificación Laboral)

Este paso agrupa el tipo de trabajador, la profesión, el nivel remunerativo, el régimen laboral, el servicio y las fechas de la carrera del trabajador.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo de Trabajador** | No | La pantalla lo marca con asterisco, pero permite avanzar sin él. Lista de tipos configurados en Mantenimiento. Se filtra según el régimen laboral elegido; si solo hay un tipo compatible, se selecciona solo. |
| **Profesión o formación ocupacional** | No | Al elegirla, el **Grupo Ocupacional** se asigna automáticamente. Las profesiones inactivas aparecen marcadas como «(inactiva)». |
| **Colegio profesional** | — | Solo lectura. Muestra el colegio que corresponde a la profesión, o «No aplica». |
| **Número de colegiatura** | No | Solo se habilita si la profesión tiene colegio profesional. |
| **Habilitación verificada por RR. HH.** | No | Casilla. Solo se habilita si la profesión tiene colegio profesional. Requiere haber escrito el número de colegiatura. |
| **Nivel Remunerativo** | No | Se habilita después de elegir la profesión y muestra solo los niveles compatibles con ella. |
| **Horas ordinarias mensuales** | No | Sección **Jornada documentada para programación médica**. Número entre 1 y 150. |
| **Sustento de la jornada** | No | Contrato, resolución o disposición que respalda la jornada. |
| **Régimen laboral** / **Condición laboral** | No | Sección **Régimen y condición laboral** (ver abajo). |
| **Grupo Ocupacional** | Sí | Se llena solo con la profesión; si eligió profesión, el campo queda bloqueado. |
| **Departamento** | No | Al elegirlo, la lista de servicios se filtra. |
| **Servicio / Área** | Sí | Si elige un servicio, el departamento se completa automáticamente. |
| **Dependencia** | No | Se usa para calcular la tolerancia de tardanza que le aplica (ver [Tolerancias](tolerancias.md)). |
| **Jefe de este servicio (podrá aprobar sus roles de turno)** | No | Casilla. Marca al empleado como jefe del servicio elegido. |
| **Cargo Laboral** | Sí | Hasta 100 caracteres. Ej.: Médico Especialista. |
| **Modalidad** | No | Nombrado, CAS, Contrato, SNP o Tercero. La pantalla lo marca con asterisco, pero permite avanzar sin él. |
| **Código MINSA** | No | Código institucional (hasta 20 caracteres). |
| **N° CMP** | No | Número del Colegio Médico (solo dígitos, hasta 10). Solo para médicos. |
| **Fecha de Ingreso** | Sí | Debe ser posterior a la fecha de nacimiento. Debajo se muestra la **Antigüedad** calculada. |
| **Resolución Nombramiento** | No | N° de resolución. |
| **Fecha de Nombramiento** | No | No puede ser anterior a la fecha de ingreso. |
| **Resolución de Cese** | No | N° de resolución. |
| **Fecha de Cese** | No | No puede ser anterior a la fecha de ingreso. |

**Régimen y condición laboral.** Seleccione el vínculo que figura en el contrato o resolución del trabajador:

1. En **Régimen laboral** elija el régimen (por ejemplo, D. Leg. 276, D. Leg. 728 o D. Leg. 1057 - CAS) o deje **Sin registrar**.
2. En **Condición laboral** elija la condición (por ejemplo, Nombrado, Contratado o Contratado CAS). Si el régimen tiene una sola condición, se selecciona sola.
3. Debajo aparece la **Base normativa** con un enlace a la norma.

Si elige un régimen pero no una condición, al guardar verá «Selecciona la condición del régimen laboral elegido.».

**Legajo, formación y contacto de emergencia (opcional).** Es una sección plegable dentro de este paso. Haga clic en su título para desplegarla:

| Campo | Descripción |
|---|---|
| **Número de legajo** | Identifica el expediente del trabajador. |
| **Documento del vínculo laboral** | Referencia del contrato o resolución. |
| **Título o formación acreditada** | Título profesional o formación. |
| **Institución de formación** | Institución que otorgó el título. |
| **Fecha del título** | Fecha de obtención. |
| **Contacto de emergencia** | Nombre de la persona a avisar. |
| **Teléfono de emergencia** | Teléfono de esa persona. |

!!! info "Normativa"
    La pantalla indica que RR. HH. debe verificar la jornada antes de enviar un rol médico y que no se deben asignar 150 horas automáticamente: hay que comprobar el régimen, el contrato y si existe un segundo empleo (R.M. 432-2025-MINSA, numerales 5.15 y 5.28).

### Paso 3: Especialidades

Solo aplica a personal médico. El botón **Agregar Especialidad** se habilita únicamente si la profesión elegida en el paso anterior es la de médico.

1. Haga clic en **Agregar Especialidad**. Aparece una fila nueva.
2. Elija la **Especialidad** (solo se listan las especialidades activas de la cartera del hospital, ver [Especialidades](especialidades.md)).
3. Escriba el **N° RNE** (Registro Nacional de Especialista), hasta 20 caracteres.
4. Marque **Validado** si ya verificó la especialidad.
5. Para quitar una fila, haga clic en el icono de la papelera.

No se puede repetir una misma especialidad en el mismo empleado.

### Paso 4: Datos Bancarios

Cuenta para el pago de remuneraciones. Todos los campos son opcionales.

| Campo | Descripción |
|---|---|
| **Banco** | Lista de bancos del Perú. |
| **RUC** | Hasta 11 dígitos. |
| **Número de Cuenta** | Entre 10 y 20 dígitos. |
| **Número CCI** | Código interbancario, solo dígitos (hasta 20). |
| **Tipo de Cuenta** | Ahorros o Corriente. |

### Paso 5: Ubicación

Domicilio del empleado. Todos los campos son opcionales.

1. Elija el **Departamento**.
2. Elija la **Provincia** (se habilita después del departamento).
3. Elija el **Distrito** (se habilita después de la provincia).
4. Escriba la **Dirección** completa (hasta 200 caracteres).

Si cambia el departamento, la provincia y el distrito se limpian.

## Editar la ficha de un empleado

1. En la lista, haga clic en el icono del lápiz (**Editar**) del empleado.
2. Se abre la ficha con el nombre del empleado como título y el subtítulo «Actualiza la ficha del colaborador». Todas las secciones aparecen en una sola página: **Identificación Personal**, **Clasificación Laboral** (incluye la jornada, el legajo y el régimen laboral), **Especialidades**, **Datos Bancarios** y **Ubicación**.
3. Modifique los datos necesarios.
4. Haga clic en **Guardar Cambios**.

Tenga en cuenta:

- El **DNI** no puede modificarse («El DNI no puede modificarse»).
- En la edición, solo **Nombres**, **Apellido Paterno** y **Apellido Materno** son obligatorios; los demás campos se validan solo si tienen valor.
- El correo debe seguir siendo único en el hospital.
- Las especialidades ya guardadas se muestran bloqueadas. Si hace clic en su icono de papelera, el sistema pregunta «¿Quitar esta especialidad del empleado?» y la elimina **de inmediato**, sin esperar a **Guardar Cambios**.
- Las especialidades nuevas se guardan recién al hacer clic en **Guardar Cambios**.
- Si debe cambiar la profesión de un médico, primero retire sus especialidades.

!!! tip "Consejo"
    Para cesar a un empleado, registre la **Resolución de Cese** y la **Fecha de Cese**. El interruptor **Empleado Activo** controla si el empleado aparece en los selectores del sistema.

## Eliminar un empleado

1. Haga clic en el icono de la papelera de la lista, o en el botón **Eliminar** de la ficha.
2. Confirme el mensaje «¿Eliminar al empleado "..."? Esta acción no se puede deshacer.».

!!! warning "Importante"
    La eliminación es definitiva. Si el trabajador solo dejó de laborar, es preferible desactivarlo y registrar su cese para conservar el historial.

## Datos de la ficha que exige la programación de médicos

Cuando un médico se incluye en un rol de turno, el sistema revisa su ficha. Para que el rol pueda enviarse y aprobarse, la ficha del médico debe tener:

- Profesión, tipo de trabajador, nivel remunerativo, grupo ocupacional y servicio.
- Número de colegiatura (o N° CMP) y la casilla **Habilitación verificada por RR. HH.** marcada.
- Fecha de ingreso y régimen/condición laboral.
- **Horas ordinarias mensuales** y **Sustento de la jornada**.
- Si realiza actividades asistenciales: al menos una especialidad activa compatible con el servicio del rol, marcada como **Validado**.

Además, si el médico está marcado como **Jefe de este servicio**, el sistema indica que su programación requiere autorización y distribución de jornada específicas. Más detalles en [Creación de Roles](../roles-de-turno/creacion-de-roles.md).

## Validaciones y mensajes frecuentes

- «El DNI debe tener 8 dígitos numéricos» — escriba exactamente 8 números.
- «Ya existe un empleado registrado con el DNI ...» — ese trabajador ya existe en el hospital; búsquelo en la lista.
- «El DNI no figura en el servicio. Activa "Registro manual" e ingresa los datos a mano.» — active **Registro manual**.
- «El servicio de identidad no respondió. Puedes continuar con registro manual.» — el servicio de consulta no está disponible; use el registro manual.
- «Solo se permiten letras, espacios, guiones y apóstrofos» — revise los nombres o apellidos.
- «El empleado debe ser mayor de edad» — revise la fecha de nacimiento.
- «El celular debe tener 9 dígitos» — corrija el número.
- «Ya existe un empleado con el correo ...» — use otro correo; no puede repetirse.
- «Debe ser posterior a la fecha de nacimiento» / «La fecha de cese es anterior a la de ingreso» / «La fecha de nombramiento es anterior a la de ingreso» — revise el orden de las fechas.
- «La cuenta bancaria debe tener entre 10 y 20 dígitos» — corrija el número de cuenta.
- «Selecciona la condición del régimen laboral elegido.» — complete **Condición laboral** o vuelva el régimen a **Sin registrar**.
- «El servicio no pertenece al departamento seleccionado.» — elija un servicio de ese departamento.
- «El tipo de trabajador no corresponde al vinculo laboral registrado.» — elija un tipo de trabajador compatible con el régimen.
- «El nivel remunerativo no corresponde a la profesion del trabajador.» — elija otro nivel.
- «Para registrar habilitacion verificada se requiere colegio y numero de colegiatura.» — escriba el número de colegiatura antes de marcar la casilla.
- «Selecciona la profesion Medico Cirujano para asignar especialidades CONAREME.» — las especialidades solo se registran para médicos.
- «Retira las especialidades medicas antes de cambiar la profesion.» — quite primero las especialidades.
- «La especialidad ya esta asignada al empleado.» / «No se puede repetir una especialidad del empleado.» — elimine la fila duplicada.
