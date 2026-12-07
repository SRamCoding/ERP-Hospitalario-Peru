# Evaluación funcional e inventario de módulos del ERP Hospitalario
Fecha de corte: 24 de septiembre de 2026. Documento de análisis del código disponible en el proyecto.

## 1. Dictamen y alcance
El ERP presenta una cobertura funcional amplia de administración multiinstitución, gestión de personal y atención hospitalaria. Existen pantallas y servicios backend para las áreas descritas, pero la presencia de código no demuestra que todos los procesos estén aceptados por usuarios ni completos para producción. No se asigna un porcentaje de finalización sin una matriz de requisitos y pruebas de aceptación.

Se revisaron menús, rutas, catálogos, routers y servicios representativos de los tres paneles, y se ejecutó la suite unitaria. No se realizaron operaciones clínicas en producción, no se consultaron datos de pacientes y no se modificó la aplicación. Esta evaluación no es una auditoría legal, certificación clínica ni prueba de penetración.

Los nombres de las tablas de inventario siguen el menú actual, incluso si aún faltan tildes o abreviaturas. Se cuenta cada acceso del menú como submódulo funcional; crear, editar y detalle no se cuentan como módulos separados. En SIGARH se expanden las 15 modalidades dinámicas de roles de turno. Los responsables indicados son una propuesta de uso, no una lectura de permisos de una cuenta real.

## 2. Resumen de los paneles
| Panel | Responsabilidad | Grupos inventariados | Submódulos / accesos |
|---|---|---:|---:|
| Admin | Gobierno de la plataforma y de los hospitales. | 7 | 17 |
| SIGARH | Personal, turnos, infraestructura y catálogos institucionales. | 14 | 66 |
| App hospitalaria | Atención, órdenes, inventarios, cuentas e historia clínica. | 28 | 101 |

Estas cantidades describen organización funcional, no licencias ni funcionalidades independientes. Facturación reutiliza Cuentas de Caja y Seguimiento reutiliza Seguimiento Paciente de Hospitalización. El total excluye perfil, login, ajustes y notificaciones, descritos como funciones transversales.

## 3. Cómo se relacionan
Admin registra el hospital, su nivel, dominio, logo, cuentas y módulos. SIGARH configura el personal, servicios, consultorios, camas, horarios y catálogos. App utiliza esa configuración para admitir pacientes, programar citas, registrar atenciones, generar órdenes y documentar resultados, dispensaciones y cobros. La historia clínica reúne la documentación disponible del paciente.

El acceso depende del panel, hospital, rol y módulos o submódulos concedidos. Un elemento del inventario puede estar oculto para un usuario o institución. En SIGARH, “Creación de Roles” se refiere a turnos/guardias; “Roles del Sistema” define permisos. Son conceptos distintos.

## 4. Admin: módulos y submódulos
### 4.1. Escritorio
Resume la plataforma y permite consultar salud y evolución de hospitales.

Responsable sugerido: Administración central. Código o agrupación: `dashboard`.

| Submódulo / acceso | Función |
|---|---|
| Escritorio | Indicadores generales y vista de la red; sus cifras dependen de los datos registrados. |

Evidencia: `frontend/layouts/admin.vue` y `backend/app/admin/dashboard/router.py`. Rutas completas en el anexo CSV.

### 4.2. Hospitales
Administra instituciones, identidad, disponibilidad y módulos.

Responsable sugerido: Administrador central. Código o agrupación: `hospitales`.

| Submódulo / acceso | Función |
|---|---|
| Listado y detalle | Consulta instituciones, estado y configuración. |
| Crear hospital | Registra hospital, dominio, nivel, logo y cuentas iniciales; solicita aprovisionamiento. |
| Editar y módulos | Edita identidad y logo, configura hospital y asignación de módulos. |
| Reintentar aprovisionamiento | Reintenta la preparación de una institución con incidencia. |

Evidencia: `frontend/layouts/admin.vue` y `backend/app/admin/hospitales/router.py`. Rutas completas en el anexo CSV.

### 4.3. Usuarios y administradores
Gestiona cuentas centrales y cuentas asociadas a hospitales.

Responsable sugerido: Administrador central. Código o agrupación: `usuarios`.

| Submódulo / acceso | Función |
|---|---|
| Administradores | Lista cuentas administrativas con el filtro del mismo módulo de usuarios. |
| Usuarios por hospital | Consulta usuarios y su relación institucional. |
| Crear y editar usuarios | Gestiona altas, edición, activación y desactivación según permisos; perfiles y empleados disponibles alimentan el formulario. |
| Recuperación MFA asistida | Existe endpoint para que otro administrador restablezca MFA de una cuenta central; verificar exposición del control en la interfaz. |

Evidencia: `frontend/layouts/admin.vue` y `backend/app/admin/usuarios/router.py`. Rutas completas en el anexo CSV.

### 4.4. Módulos
Administra el catálogo y las dependencias funcionales.

Responsable sugerido: Administrador central. Código o agrupación: `modulos`.

| Submódulo / acceso | Función |
|---|---|
| Catálogo | Consulta y habilita/deshabilita módulos. |
| Dependencias | Crea o elimina relaciones de dependencia entre módulos. |

Evidencia: `frontend/layouts/admin.vue` y `backend/app/admin/modulos/router.py`. Rutas completas en el anexo CSV.

### 4.5. Niveles hospitalarios
Define categorías institucionales y módulos correspondientes.

Responsable sugerido: Administrador central. Código o agrupación: `niveles_hospitalarios`.

| Submódulo / acceso | Función |
|---|---|
| Niveles | Lista, crea, edita y elimina niveles según restricciones; consulta módulos por nivel. |

Evidencia: `frontend/layouts/admin.vue` y `backend/app/admin/niveles_hospitalarios/router.py`. Rutas completas en el anexo CSV.

### 4.6. Reportes
Consolida información administrativa y permite descarga.

Responsable sugerido: Administración y supervisión. Código o agrupación: `reportes`.

| Submódulo / acceso | Función |
|---|---|
| Mensuales | Consulta el resumen mensual del sistema. |
| Hospitales y módulos | Cruza instituciones con su asignación de módulos. |
| Exportar datos | Descarga CSV de hospitales, usuarios o auditoría; revisar límites informados por la pantalla. |

Evidencia: `frontend/layouts/admin.vue` y `backend/app/admin/reportes/router.py`. Rutas completas en el anexo CSV.

### 4.7. Auditoría
Consulta acciones centrales y por hospital; incorpora seguimiento del fallback.

Responsable sugerido: Auditores y administradores. Código o agrupación: `auditoria`.

| Submódulo / acceso | Función |
|---|---|
| Auditoría ERP | Consulta eventos centrales, filtros y resumen; backend expone estado y reintento del fallback. |
| Auditoría por hospital | Consulta eventos filtrados por institución. |

Evidencia: `frontend/layouts/admin.vue` y `backend/app/admin/auditoria/router.py`. Rutas completas en el anexo CSV.

## 5. SIGARH: módulos y submódulos
### 5.1. Recursos Humanos
Mantiene el registro laboral y la asistencia del personal.

Responsable sugerido: Recursos Humanos. Código o agrupación: `sigarh_recursos_humanos`.

| Submódulo / acceso | Función |
|---|---|
| Empleados | Registra empleados, datos personales, vínculo laboral, especialidades y consulta DNI cuando el proveedor está disponible. |
| Especialidades | Administra especialidades asociables al personal. |
| Dias Feriados | Configura días feriados. |
| Registro de Asistencia | Registra y consulta asistencia del empleado. |
| Tolerancias | Configura tolerancias de asistencia. |
| Motivos de Justificacion | Mantiene motivos para justificar ausencias o incidencias. |
| Justificaciones e Inasistencias | Registra, revisa y decide justificaciones e inasistencias. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/rrhh/router.py`. Rutas completas en el anexo CSV.

### 5.2. Movimientos
Tramita incidencias y solicitudes laborales con aprobación y seguimiento.

Responsable sugerido: Personal solicitante y RRHH. Código o agrupación: `sigarh_movimientos`.

| Submódulo / acceso | Función |
|---|---|
| Justificacion y Vacaciones | Registra vacaciones y sus decisiones. |
| Tramitar Licencia | Crea solicitudes de licencia. |
| Estado Licencia | Consulta y sigue licencias, con aprobación o rechazo según permiso. |
| Tramitar Cambio de Turno | Solicita un cambio de turno. |
| Estado Cambio Turno | Consulta y gestiona decisiones de cambios de turno. |
| Tramitar Papeleta | Tramita una papeleta de salida. |
| Estado de Papeletas | Consulta papeletas y registra decisiones y retorno. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/movimientos/router.py`. Rutas completas en el anexo CSV.

### 5.3. Creacion de Roles
Prepara roles de turnos y guardias por categoría de personal y modalidad. No son roles de permisos.

Responsable sugerido: Programadores y jefes de servicio. Código o agrupación: `sigarh_creacion_roles`.

| Submódulo / acceso | Función |
|---|---|
| Prof. Salud - Médicos / Rol Ordinario | Prepara, edita y envía a revisión la programación de Prof. Salud - Médicos / Rol Ordinario. Incluye personal, actividades y turnos según modalidad. |
| Prof. Salud - Médicos / Rol Horas Complementarias | Prepara, edita y envía a revisión la programación de Prof. Salud - Médicos / Rol Horas Complementarias. Incluye personal, actividades y turnos según modalidad. |
| Prof. Salud - Médicos / Rol de Retén | Prepara, edita y envía a revisión la programación de Prof. Salud - Médicos / Rol de Retén. Incluye personal, actividades y turnos según modalidad. |
| Prof. Salud - Médicos / Rol Ordinario sin Actividad | Prepara, edita y envía a revisión la programación de Prof. Salud - Médicos / Rol Ordinario sin Actividad. Incluye personal, actividades y turnos según modalidad. |
| Otros Prof. de la Salud / Rol Ordinario | Prepara, edita y envía a revisión la programación de Otros Prof. de la Salud / Rol Ordinario. Incluye personal, actividades y turnos según modalidad. |
| Otros Prof. de la Salud / Rol Horas Complementarias | Prepara, edita y envía a revisión la programación de Otros Prof. de la Salud / Rol Horas Complementarias. Incluye personal, actividades y turnos según modalidad. |
| Otros Prof. de la Salud / Rol de Retén | Prepara, edita y envía a revisión la programación de Otros Prof. de la Salud / Rol de Retén. Incluye personal, actividades y turnos según modalidad. |
| Otros Prof. de la Salud / Rol Ordinario con Actividad | Prepara, edita y envía a revisión la programación de Otros Prof. de la Salud / Rol Ordinario con Actividad. Incluye personal, actividades y turnos según modalidad. |
| Otros Prof. de la Salud / Rol Horas Complementarias con Actividad | Prepara, edita y envía a revisión la programación de Otros Prof. de la Salud / Rol Horas Complementarias con Actividad. Incluye personal, actividades y turnos según modalidad. |
| Residentes de Medicina / Rol Ordinario | Prepara, edita y envía a revisión la programación de Residentes de Medicina / Rol Ordinario. Incluye personal, actividades y turnos según modalidad. |
| Técnicos y Auxiliares / Rol Ordinario | Prepara, edita y envía a revisión la programación de Técnicos y Auxiliares / Rol Ordinario. Incluye personal, actividades y turnos según modalidad. |
| Técnicos y Auxiliares / Rol Horas Complementarias | Prepara, edita y envía a revisión la programación de Técnicos y Auxiliares / Rol Horas Complementarias. Incluye personal, actividades y turnos según modalidad. |
| Técnicos y Auxiliares / Rol de Retén | Prepara, edita y envía a revisión la programación de Técnicos y Auxiliares / Rol de Retén. Incluye personal, actividades y turnos según modalidad. |
| Técnicos y Auxiliares / Rol Ordinario con Actividad | Prepara, edita y envía a revisión la programación de Técnicos y Auxiliares / Rol Ordinario con Actividad. Incluye personal, actividades y turnos según modalidad. |
| Internos de Medicina / Rol de Turnos | Prepara, edita y envía a revisión la programación de Internos de Medicina / Rol de Turnos. Incluye personal, actividades y turnos según modalidad. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/creacion_roles/router.py`. Rutas completas en el anexo CSV.

### 5.4. Roles Pendientes
Revisa propuestas de programación y solicitudes de modificación.

Responsable sugerido: Jefaturas y aprobadores. Código o agrupación: `sigarh_roles_pendientes`.

| Submódulo / acceso | Función |
|---|---|
| Bandeja de Roles | Consulta roles enviados, diagnóstico y decisiones de aprobación o rechazo. |
| Solicitudes de Modificacion | Evalúa solicitudes de cambio sobre roles previamente aprobados. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/roles_pendientes/router.py`. Rutas completas en el anexo CSV.

### 5.5. Roles Aprobados
Consulta programación autorizada y gestiona solicitudes posteriores de cambio.

Responsable sugerido: Jefaturas y personal autorizado. Código o agrupación: `sigarh_roles_aprobados`.

| Submódulo / acceso | Función |
|---|---|
| Roles Aprobados | Consulta roles aprobados y solicita modificaciones. La aprobación se vincula con agenda médica según el circuito implementado. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/roles_aprobados/router.py`. Rutas completas en el anexo CSV.

### 5.6. Infraestructura
Mantiene catálogos de infraestructura y consultorios.

Responsable sugerido: Administración del hospital. Código o agrupación: `sigarh_infraestructura`.

| Submódulo / acceso | Función |
|---|---|
| Catalogos | Administra categorías y registros de infraestructura. |
| Consultorios | Registra consultorios utilizados en programación y atención. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/infraestructura/router.py`. Rutas completas en el anexo CSV.

### 5.7. Infraestructura Hospitalaria
Configura ubicación física y capacidad de internamiento.

Responsable sugerido: Administración y hospitalización. Código o agrupación: `sigarh_infraestructura_hosp`.

| Submódulo / acceso | Función |
|---|---|
| Pisos | Administra pisos. |
| Salas | Administra salas y generación de camas. |
| Camas | Administra camas y sus estados. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/infraestructura_hosp/router.py`. Rutas completas en el anexo CSV.

### 5.8. Config. Farmacia
Mantiene la configuración maestra de farmacia.

Responsable sugerido: Responsables de farmacia. Código o agrupación: `sigarh_config_farmacia`.

| Submódulo / acceso | Función |
|---|---|
| Almacenes / Farmacias | Registra almacenes y farmacias. |
| Medicamentos e Insumos | Administra medicamentos e insumos; incluye catálogos auxiliares y proveedores en el backend. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/config_farmacia/router.py`. Rutas completas en el anexo CSV.

### 5.9. Config. Financiera
Define catálogos que alimentan cuentas y cobros.

Responsable sugerido: Administración financiera. Código o agrupación: `sigarh_config_financiera`.

| Submódulo / acceso | Función |
|---|---|
| Seguros | Configura seguros y planes. |
| Cajas | Administra cajas disponibles. |
| Tarifario | Mantiene prestaciones y tarifas. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/config_financiera/router.py`. Rutas completas en el anexo CSV.

### 5.10. Laboratorio
Configura el catálogo de exámenes de laboratorio.

Responsable sugerido: Responsables de laboratorio. Código o agrupación: `sigarh_laboratorio`.

| Submódulo / acceso | Función |
|---|---|
| Examenes de Laboratorio | Crea, consulta y actualiza exámenes del catálogo. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/laboratorio/router.py`. Rutas completas en el anexo CSV.

### 5.11. Imagenologia
Configura el catálogo de estudios de imágenes.

Responsable sugerido: Responsables de imagenología. Código o agrupación: `sigarh_imagenologia`.

| Submódulo / acceso | Función |
|---|---|
| Examenes de Imagenologia | Crea, consulta y actualiza exámenes de imagenología. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/imagenologia/router.py`. Rutas completas en el anexo CSV.

### 5.12. Nutricion
Controla raciones, entregas y cambios operativos del servicio.

Responsable sugerido: Nutrición. Código o agrupación: `sigarh_nutricion`.

| Submódulo / acceso | Función |
|---|---|
| Registro de Raciones | Registra y actualiza raciones. |
| Generar Reportes | Genera reportes de raciones. |
| Entrega de Raciones | Marca y consulta entrega de raciones. |
| Cambios de Turno | Registra cambios de turno del servicio de nutrición. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/nutricion/router.py`. Rutas completas en el anexo CSV.

### 5.13. General
Mantiene catálogos clínicos comunes y parámetros de procedimientos.

Responsable sugerido: Administración de catálogos. Código o agrupación: `sigarh_general`.

| Submódulo / acceso | Función |
|---|---|
| Diagnosticos CIE-10 | Administra diagnósticos CIE-10. |
| Paquetes | Administra paquetes. |
| Tiempos Procedimientos | Configura tiempos de procedimientos. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/general/router.py`. Rutas completas en el anexo CSV.

### 5.14. Mantenimiento
Configura la estructura organizativa, cuentas y reglas maestras de personal.

Responsable sugerido: Administradores SIGARH. Código o agrupación: `sigarh_mantenimiento`.

| Submódulo / acceso | Función |
|---|---|
| Usuarios | Administra cuentas de acceso del hospital. |
| Departamentos | Mantiene departamentos organizativos. |
| Servicios | Configura servicios y estructura asociada. |
| Dependencias | Mantiene dependencias organizativas. |
| Tipos de Trabajador | Clasifica tipos de trabajador. |
| Tipos de Guardia | Mantiene tipos de guardia. |
| Niveles Remunerativos | Configura niveles remunerativos; no acredita cálculo integral de planillas. |
| Horarios de Guardia | Configura horarios de guardia. |
| Tipos de Actividad | Clasifica tipos de actividad. |
| Actividades | Mantiene actividades para programación. |
| Guardias Valorizadas | Configura valorización de guardias. |
| Roles del Sistema | Define roles de permisos del sistema, distintos de los roles de turnos. |
| Perfiles de Usuario | Configura perfiles y accesos asignables a usuarios. |
| Profesiones | Mantiene profesiones. |
| Grupos Ocupacionales | Mantiene grupos ocupacionales. |

Evidencia: `frontend/composables/useSigarhNav.ts` y `backend/app/sigarh/mantenimiento/router.py`. Rutas completas en el anexo CSV.

## 6. App hospitalaria: módulos y submódulos
### 6.1. Admisión
Gestiona el ingreso administrativo del paciente y la organización de su atención.

Responsable sugerido: Admisión y recepción. Código o agrupación: `admision`.

| Submódulo / acceso | Función |
|---|---|
| Citados | Consulta pacientes citados y datos de su cita. |
| Pacientes | Registra y actualiza identidad, contacto y antecedentes administrativos del paciente. |
| Altas | Consulta altas registradas de pacientes. |
| Agendamiento | Reserva, consulta y organiza citas y cupos. |
| Anuncios | Publica y administra anuncios internos. |
| Programacion Medica | Gestiona programación de médicos, horarios y disponibilidad; se vincula con consulta externa. |
| Lista Espera | Registra demanda pendiente y permite atender o cancelar la espera. |
| Mensajito | Envía y consulta mensajes internos y controla su lectura. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/admision/router.py`. Rutas completas en el anexo CSV.

### 6.2. Hospitalizacion
Gestiona internamientos, ocupación y evolución durante la estancia.

Responsable sugerido: Hospitalización, enfermería y médicos. Código o agrupación: `hospitalizacion`.

| Submódulo / acceso | Función |
|---|---|
| Hospitalizaciones | Registra internamientos y altas; admite destinos procedentes de emergencia. |
| Panel de Camas | Consulta camas y disponibilidad por ubicación. |
| Seguimiento Paciente | Revisa evolución y notas del paciente internado. |
| Censo Diario | Consolida ocupación y movimientos diarios; dispone de exportación. |
| Interconsultas | Solicita y consulta evaluaciones de otros servicios. |
| Consentimientos Inf. | Registra y consulta consentimientos y su revocación; permite PDF. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/hospitalizacion/router.py`. Rutas completas en el anexo CSV.

### 6.3. Consulta Externa
Coordina la consulta ambulatoria desde la cita hasta el cierre de la atención.

Responsable sugerido: Médicos, triaje y admisión. Código o agrupación: `consulta_externa`.

| Submódulo / acceso | Función |
|---|---|
| Citas por Confirmar | Confirma citas pendientes. |
| Registro de Triaje | Registra triaje y datos previos a la atención. |
| Registro de atenciones | Documenta consulta, diagnósticos, indicaciones y órdenes; permite cierre clínico. |
| Ficha Covid | Acceso a fichas asociadas a COVID; revisar el circuito compartido de fichas. |
| Calendario Medico | Visualiza agenda y programación del médico. |
| Bandeja electronica | Consulta documentos y atenciones de la bandeja clínica. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/consulta_externa/router.py`. Rutas completas en el anexo CSV.

### 6.4. Emergencia
Gestiona la admisión y atención de urgencia y el destino posterior del paciente.

Responsable sugerido: Admisión de emergencia y médicos. Código o agrupación: `emergencia`.

| Submódulo / acceso | Función |
|---|---|
| Admisión de emergencia | Registra ingreso y triaje de emergencia. |
| Atenciones | Documenta evaluación, diagnóstico, tratamiento y cierre de atención; genera ficha PDF. |
| Observación / Hospitalización | Gestiona destinos a observación o internamiento y su continuidad. |
| Interconsultas | Consulta y deriva evaluaciones interconsultadas. |
| Referencias | Gestiona el destino de referencia desde emergencia. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/emergencia/router.py`. Rutas completas en el anexo CSV.

### 6.5. Referencias
Gestiona derivaciones y contrarreferencias entre establecimientos.

Responsable sugerido: Referencias y médicos. Código o agrupación: `referencias`.

| Submódulo / acceso | Función |
|---|---|
| Referencias | Registra, admite y resuelve referencias; documenta contrarreferencia y comprobantes. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/referencias/router.py`. Rutas completas en el anexo CSV.

### 6.6. Laboratorio
Gestiona órdenes, recepción, procesamiento y resultados de laboratorio.

Responsable sugerido: Laboratorio. Código o agrupación: `laboratorio`.

| Submódulo / acceso | Función |
|---|---|
| Ordenes de Laboratorio | Consulta y registra órdenes de exámenes. |
| Movimientos | Gestiona movimientos y estados operativos, resultados, tickets e informes. |
| Cupos | Configura disponibilidad de atención para laboratorio. |
| Ficha Covid | Registra y consulta fichas COVID del circuito de laboratorio. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/laboratorio/router.py`. Rutas completas en el anexo CSV.

### 6.7. Imagenes
Gestiona órdenes y producción de exámenes de imagen y sus informes.

Responsable sugerido: Imagenología. Código o agrupación: `imagenes`.

| Submódulo / acceso | Función |
|---|---|
| Atenciones | Registra y sigue órdenes, movimientos e informes de imágenes. |
| Tickets | Consulta e imprime tickets del circuito de imágenes. |
| Hospitalizados | Consulta exámenes de pacientes hospitalizados. |
| Reimpresiones | Reimprime documentos de atenciones previamente registradas. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/imagenes/router.py`. Rutas completas en el anexo CSV.

### 6.8. Farmacia
Controla recetas, dispensación e inventario por almacén, producto y lote.

Responsable sugerido: Farmacia y almacén. Código o agrupación: `farmacia`.

| Submódulo / acceso | Función |
|---|---|
| Recetas | Consulta recetas y sus ítems; dispensa y genera PDF. |
| Ingreso Almacén | Registra entradas al almacén. |
| Salida Almacén | Registra salidas del almacén. |
| Ingreso Farmacia | Registra entradas a farmacia. |
| Salida Farmacia | Registra salidas de farmacia. |
| Medicamentos | Consulta medicamentos e insumos del catálogo. |
| Farmacotecnia | Registra preparaciones y cambios de estado de farmacotecnia. |
| ICI Diario | Resume ingresos, salidas y valor de salidas por medicamento. |
| IDI Diario | Presenta detalle de salidas confirmadas del período. |
| Saldos | Consulta existencias por almacén y producto. |
| Kardex - PDF | Consulta movimientos de inventario y exporta kardex. |
| Saldo Almacén | Consulta saldos filtrados por almacén. |
| DIGEMID | Actualmente reutiliza la consulta de saldos; no acredita formato regulatorio específico. |
| Venta Farmacia | Acceso al circuito de salida/venta de medicamentos; revisar conciliación con Caja. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/farmacia/router.py`. Rutas completas en el anexo CSV.

### 6.9. Caja
Administra cuentas, sesiones de caja, cobros y comprobantes internos.

Responsable sugerido: Cajeros y administración financiera. Código o agrupación: `caja`.

| Submódulo / acceso | Función |
|---|---|
| Comprobantes de Pago | Consulta cobros y emite comprobantes internos. |
| Cuentas | Consulta cuentas y cargos del paciente. |
| Cobro por Paciente | Registra cobros aplicados a la cuenta del paciente. |
| Mi Caja | Abre, consulta y cierra turnos de caja. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/caja/router.py`. Rutas completas en el anexo CSV.

### 6.10. Archivo Clinico
Gestiona historias clínicas, archivo y exportación documental del paciente.

Responsable sugerido: Archivo clínico y personal autorizado. Código o agrupación: `archivo_clinico`.

| Submódulo / acceso | Función |
|---|---|
| HC Electronica | Consulta la historia electrónica y documentación clínica disponible. |
| Historias Clinicas | Busca historias; permite ficha y HC completa en PDF con datos institucionales. |
| Movimientos de H.C. | Registra y consulta movimientos de la historia entre responsables o servicios. |
| Personal de Archivo | Consulta el personal de archivo. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/archivo_clinico/router.py`. Rutas completas en el anexo CSV.

### 6.11. SIS
Prepara información de atenciones para FUA y consulta afiliaciones registradas.

Responsable sugerido: Seguros y admisión. Código o agrupación: `sis`.

| Submódulo / acceso | Función |
|---|---|
| Formato FUA | Genera y revisa FUA, estados y PDF a partir de atenciones. |
| Afiliaciones SIS | Consulta afiliaciones SIS; no se acredita aquí una verificación externa en línea. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/sis/router.py`. Rutas completas en el anexo CSV.

### 6.12. HIS
Consolida registros de atención para reportes HIS y control de envíos.

Responsable sugerido: Estadística y responsables HIS. Código o agrupación: `his`.

| Submódulo / acceso | Función |
|---|---|
| Registro HIS de la MicroRed | Gestiona lotes o registros de envío por período; marcar enviado actualiza estado local. |
| Formato HIS | Consulta el formato HIS y exporta CSV. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/his/router.py`. Rutas completas en el anexo CSV.

### 6.13. Informes
Consolida información operativa de atención y disponibilidad.

Responsable sugerido: Jefaturas y estadística. Código o agrupación: `informes`.

| Submódulo / acceso | Función |
|---|---|
| Reporte por Medico | Consulta producción por médico y exporta CSV. |
| Reportes de Hospitalizacion | Resume información de hospitalización. |
| Gestion Cupos | Analiza cupos por fecha, médico y servicio. |
| Gestion Tickets | Consulta tickets por estados. |
| Visor Colas | Visualiza las colas operativas de atención. |
| Externos | Consulta información de externos y exporta CSV; revisar cobertura del reporte con el área usuaria. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/informes/router.py`. Rutas completas en el anexo CSV.

### 6.14. TeleSalud
Organiza solicitudes y programación de teleconsultas.

Responsable sugerido: Coordinación de telesalud y médicos. Código o agrupación: `telesalud`.

| Submódulo / acceso | Función |
|---|---|
| Resumen Teleconsultas | Resume teleconsultas por período. |
| Guia Rapida MINSA | Presenta guía informativa de telesalud; no equivale a integración MINSA. |
| Formulario Solicitud | Registra solicitudes y permite programación o rechazo. |
| Monitor | Visualiza teleconsultas del día. |
| Medicos | Consulta profesionales habilitados. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/telesalud/router.py`. Rutas completas en el anexo CSV.

### 6.15. Servicio Social
Registra intervenciones y gestiones de asistencia social del paciente.

Responsable sugerido: Trabajo social. Código o agrupación: `servicio_social`.

| Submódulo / acceso | Función |
|---|---|
| Servicio Social | Abre casos, registra gestiones y cierra intervenciones sociales. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/servicio_social/router.py`. Rutas completas en el anexo CSV.

### 6.16. Facturación
Ofrece acceso a cuentas del paciente desde el grupo Facturación.

Responsable sugerido: Administración financiera. Código o agrupación: `facturacion`.

| Submódulo / acceso | Función |
|---|---|
| Estado de Cuenta | Reutiliza la misma pantalla de cuentas de Caja; no constituye un motor separado de facturación electrónica. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/caja/router.py`. Rutas completas en el anexo CSV.

### 6.17. Fact - Config
Permite consultar catálogos utilizados en cargos y operaciones financieras.

Responsable sugerido: Administración y responsables de catálogos. Código o agrupación: `fact_config`.

| Submódulo / acceso | Función |
|---|---|
| Catalogo de Bienes e Insumos | Consulta bienes e insumos y su detalle. |
| Catalogo de Servicios | Consulta servicios y su detalle. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/fact_config/router.py`. Rutas completas en el anexo CSV.

### 6.18. Seguridad
Permite consultar personal y datos de acceso asociados al hospital.

Responsable sugerido: Responsables autorizados de seguridad. Código o agrupación: `seguridad`.

| Submódulo / acceso | Función |
|---|---|
| Empleados | Consulta empleados, detalle y contexto de roles; no sustituye la administración global de usuarios. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/seguridad/router.py`. Rutas completas en el anexo CSV.

### 6.19. General
Expone catálogos comunes utilizados en la atención.

Responsable sugerido: Personal autorizado. Código o agrupación: `general`.

| Submódulo / acceso | Función |
|---|---|
| Servicios | Consulta servicios disponibles. |
| Diagnósticos | Consulta diagnósticos y clasificación CIE-10. |
| Paquetes | Consulta paquetes de prestaciones. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/general/router.py`. Rutas completas en el anexo CSV.

### 6.20. Epidemiologia
Registra fichas de vigilancia y su estado de envío.

Responsable sugerido: Epidemiología. Código o agrupación: `epidemiologia`.

| Submódulo / acceso | Función |
|---|---|
| Ficha Covid | Registra fichas COVID. |
| Ficha Cancer | Registra fichas de cáncer. |
| Ficha Diabetes | Registra fichas de diabetes. |
| Ficha Dengue | Registra fichas de dengue. |
| Ficha Leptospirosis | Registra fichas de leptospirosis. El envío registrado es un estado local. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/epidemiologia/router.py`. Rutas completas en el anexo CSV.

### 6.21. Procedimientos
Organiza asignaciones y ejecución de procedimientos asistenciales.

Responsable sugerido: Profesionales y coordinación de procedimientos. Código o agrupación: `procedimientos`.

| Submódulo / acceso | Función |
|---|---|
| Atenciones | Registra atenciones, consentimiento y realización o cancelación del procedimiento. |
| Asignaciones | Asigna o retira profesionales de procedimientos. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/procedimientos/router.py`. Rutas completas en el anexo CSV.

### 6.22. Auditoria
Permite consultar trazabilidad de acciones en el hospital.

Responsable sugerido: Auditores y jefaturas autorizadas. Código o agrupación: `auditoria`.

| Submódulo / acceso | Función |
|---|---|
| Auditoria | Consulta eventos y detalle de auditoría. |
| Auditoria General | Presenta resumen general, filtros y exportación de auditoría. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/auditoria/router.py`. Rutas completas en el anexo CSV.

### 6.23. Hemodialisis
Gestiona pacientes y sesiones del servicio de hemodiálisis.

Responsable sugerido: Equipo de hemodiálisis. Código o agrupación: `hemodialisis`.

| Submódulo / acceso | Función |
|---|---|
| Hemodialis | Registra pacientes del programa y cambios de estado. |
| Sesiones | Registra sesiones y su evolución de estado. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/hemodialisis/router.py`. Rutas completas en el anexo CSV.

### 6.24. Banco de Sangre
Gestiona solicitudes transfusionales e inventario de hemocomponentes.

Responsable sugerido: Banco de sangre. Código o agrupación: `banco_sangre`.

| Submódulo / acceso | Función |
|---|---|
| Solicitud Transfusional | Registra solicitudes, asigna componentes, documenta compatibilidad y dispensación. |
| Movimientos | Consulta donantes, unidades, tamizaje, fraccionamiento, componentes e inventario y movimientos del circuito. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/banco_sangre/router.py`. Rutas completas en el anexo CSV.

### 6.25. Salud Ambiental
Registra defunciones y documentación asociada.

Responsable sugerido: Responsable de registros y salud ambiental. Código o agrupación: `salud_ambiental`.

| Submódulo / acceso | Función |
|---|---|
| Defunciones | Registra defunciones, consulta detalle y genera PDF; marcar enviado no prueba interoperabilidad externa. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/salud_ambiental/router.py`. Rutas completas en el anexo CSV.

### 6.26. Medicina Fisica
Planifica programas y sesiones de rehabilitación.

Responsable sugerido: Tecnólogos y coordinación de rehabilitación. Código o agrupación: `medicina_fisica`.

| Submódulo / acceso | Función |
|---|---|
| Sesiones M. Física | Agenda y registra ejecución de sesiones. |
| Programas | Crea y actualiza programas de rehabilitación. |
| Tablero Control | Resume actividad del servicio. |
| Tecnologo por Programa | Asigna tecnólogos a programas. |
| Reprogramaciones Bloque | Reprograma conjuntos de sesiones. |
| Bloqueo de Programación | Bloquea o desbloquea disponibilidad programada. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/medicina_fisica/router.py`. Rutas completas en el anexo CSV.

### 6.27. Firma Electronica
Centraliza la bandeja de documentos sujetos a cierre o firma interna.

Responsable sugerido: Profesionales autorizados. Código o agrupación: `firma_electronica`.

| Submódulo / acceso | Función |
|---|---|
| Bandeja | Consulta pendientes, firma documentos soportados y consulta registros. No se acredita firma digital certificada. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/firma_electronica/router.py`. Rutas completas en el anexo CSV.

### 6.28. Seguimiento
Acceso adicional al seguimiento de hospitalización.

Responsable sugerido: Médicos y enfermería. Código o agrupación: `seguimiento`.

| Submódulo / acceso | Función |
|---|---|
| Seguimiento | Reutiliza la pantalla de seguimiento del paciente hospitalizado. |

Evidencia: `frontend/composables/useHospitalNav.ts` y `backend/app/hospital/hospitalizacion/router.py`. Rutas completas en el anexo CSV.

## 7. Funciones transversales y salidas documentales
| Función | Alcance observado |
|---|---|
| Autenticación | Accesos separados para Admin, SIGARH y App; sesión y controles por panel. Admin contempla MFA/TOTP y existe restablecimiento asistido por otro administrador. |
| Perfil | Cada panel ofrece consulta y actualización de datos de perfil mediante su router correspondiente. |
| Escritorios SIGARH y App | Vistas de resumen; App incluye una vista orientada al médico. Son accesos generales, adicionales a los grupos del inventario. |
| Notificaciones y búsqueda | Admin incluye búsqueda global y notificaciones; SIGARH cuenta con notificaciones. No se presume que existan notificaciones equivalentes en todas las áreas de App. |
| Ajustes de App | Preferencias de visualización por cuenta/hospital en el navegador y accesos a catálogos permitidos. No es administración de infraestructura técnica. |
| Identidad institucional | Nombre, logo y datos del hospital en creación/edición; landing y accesos institucionales. Logo incorporado en la portada de la HC PDF. |
| Historia clínica PDF | Ficha o historia completa con datos registrados, movimientos y evidencia de cierre disponible. Para DNI válido, HC usa DNI y conserva alias anteriores. Adjuntos externos se referencian, no necesariamente se incorporan al archivo. |
| Documentos clínicos | Hay PDFs para circuitos específicos como atención de emergencia, resultados, FUA, consentimientos, recetas y censo; revisar cada formato con su área usuaria. |
| Exportaciones | CSV/PDF según pantalla y servicio. Un formato disponible no equivale a homologación o aceptación por una entidad externa. |
| Separación institucional | Existe selección de hospital y controles de tenant. La eficacia integral debe probarse con roles y bases de hospitales distintos. |

## 8. Evaluación técnica actual y límites verificados
| Hallazgo | Evidencia / resultado | Implicación |
|---|---|---|
| Pruebas unitarias | 239 aprobadas, 2 fallidas, 12 subtests aprobados, 23 advertencias. Comando: python -m pytest tests/unit -q --disable-warnings --tb=short. | La suite no está completamente verde. Las dos fallas comparan el resultado del fallback de auditoría: ahora incluye errores: 0 y la expectativa no lo incluye. Revisar el contrato y actualizar las pruebas o la implementación según lo acordado; no demuestra por sí solo pérdida de auditoría. |
| Servicios Windows | HisErpBackend, HisErpFrontend e HisErpWorker: Running al revisar. | Actualiza el hallazgo del escaneo anterior: worker ya no está detenido. Running no acredita consumo correcto de tareas ni scheduler. |
| Caja / Facturación | backend/app/hospital/caja/models.py declara ledger interno sin facturación electrónica SUNAT. | Si se requiere emisión electrónica, falta acreditar o implementar ese circuito. El grupo Facturación no agrega un motor distinto a Caja. |
| DIGEMID | farmacia/service.py, función report: digemid utiliza list_stock igual que saldos. | No tratar la pantalla como reporte regulatorio específico validado. |
| HIS y Epidemiología | cerrar_envio y marcar_enviado actualizan estados y fechas locales. | El botón de envío no demuestra transmisión efectiva a una entidad externa. |
| Firma electrónica | Cierre clínico y evidencia interna con hash; bandeja de firma y HC PDF disponibles. | No se acredita firma digital con certificado. Acordar el nivel de firma requerido y validar el circuito. |
| Recuperación MFA | admin/usuarios/router.py incorpora POST /usuarios/{id}/mfa/resetear para otra cuenta; totp.py mantiene comentario histórico de ausencia de flujo propio. | No repetir como vigente que solo hay recuperación manual por BD. Documentar el procedimiento asistido y probar permisos, registro de auditoría y efecto sobre sesiones. |
| Documentación de permisos | El encabezado de submodulos.py habla de fases pendientes, pero rrhh/router.py ya exige submódulos específicos y mantenimiento/router.py aplica autorización por recurso. | Parte de los comentarios quedó desactualizada. Verificar código por módulo; no afirmar granularidad completa sin pruebas. |
| Operación y aceptación | No se ejecutaron flujos completos de todos los módulos ni restauración de respaldos en esta evaluación. | Pendiente acreditar aceptación funcional, aislamiento entre hospitales, recuperación y rendimiento con volúmenes representativos. |

El resultado anterior de 241 pruebas aprobadas correspondía a otra revisión. Este documento utiliza el resultado actual de 239 aprobadas y 2 fallidas; no se modificaron las pruebas para ocultar la diferencia.

## 9. Flujos que deben aceptarse antes de cerrar la entrega
| Flujo | Comprobación de aceptación recomendada |
|---|---|
| Alta institucional | Crear hospital → completar aprovisionamiento → asignar módulos → abrir accesos con logo/nombre correctos → comprobar aislamiento. |
| Personal y programación | Empleado → rol de turnos → envío → aprobación → agenda disponible → modificación aprobada sin duplicar cupos. |
| Consulta ambulatoria | Paciente → cita → confirmación → triaje → atención → órdenes/receta → cierre → HC PDF. |
| Emergencia e internamiento | Ingreso → triaje → atención → destino → cama/interconsulta/referencia → seguimiento → alta y censo. |
| Diagnóstico | Orden → recepción → procesamiento → resultados/informe → visualización en contexto del paciente y trazabilidad. |
| Farmacia y caja | Ingreso de lote → stock → receta → dispensación → cargo/cobro → comprobante → anulación o devolución consistente. |
| Archivo y firma | Acceso permitido → HC/DNI y alias → movimientos → cierre verificado → PDF legible con paginación y confidencialidad. |
| Seguridad | Usuario de otro hospital sin acceso a datos ajenos; pruebas de lectura/escritura y revocación de permisos. |
| Operación | Restaurar central y un tenant desde respaldo; comprobar tareas pendientes, auditoría y monitoreo tras reinicio. |

## 10. Prioridades sugeridas
1. Revisar las dos fallas unitarias de auditoría y dejar el contrato cubierto por pruebas.
2. Acordar alcance de SUNAT, DIGEMID, envíos externos y firma certificada. Separar registro interno de integración externa.
3. Ejecutar los flujos integrales de aceptación por hospital, perfil y servicio.
4. Revisar recuperación MFA, revocación de sesiones, auditoría, respaldos y restauración.
5. Depurar nombres, rutas duplicadas y comentarios desactualizados; elaborar manuales por perfil.
6. Medir carga y tiempos con volúmenes acordados, y registrar aprobación de cada área usuaria.

## 11. Fuentes y criterio de actualización
- `frontend/layouts/admin.vue`
- `frontend/composables/useSigarhNav.ts`
- `frontend/composables/useHospitalNav.ts`
- `frontend/composables/useRolesTurno.ts`
- `backend/app/tenants/modulos/submodulos.py`
- `backend/main.py`
- `backend/app/admin`
- `backend/app/sigarh`
- `backend/app/hospital`
- `backend/tests/unit`
- `SCAN_ERP_2026-09-22.md`
- `CAMBIOS_HC_IDENTIDAD_2026-09-23.md`

La navegación sirve para delimitar el inventario; los routers y servicios precisan el comportamiento. Los documentos históricos son antecedentes y no reemplazan la comprobación actual. El CSV adjunto ofrece una fila por submódulo con ruta, responsable sugerido y fuentes; los nombres de API y menús no deben interpretarse como certificaciones o integraciones externas verificadas.

## 12. Glosario
| Término | Significado en este documento |
|---|---|
| Tenant | Hospital o institución dentro de la plataforma. |
| Módulo | Grupo funcional del menú o agrupación administrativa documentada. |
| Submódulo | Pantalla o acceso funcional dentro de un grupo. |
| Rol de turno | Programación laboral de personas, guardias y actividades. |
| Rol del sistema | Conjunto de permisos de acceso. |
| HC | Historia clínica del paciente. |
| FUA | Formato Único de Atención usado en el circuito SIS. |
| MFA/TOTP | Segundo factor mediante código temporal de autenticación. |
| Kardex | Historial de movimientos de inventario. |
| Cierre interno | Registro de cierre y evidencia del sistema; no implica certificado digital. |