# Hallazgos detectados al redactar los manuales (2026-10-22)

Al documentar cada pantalla contra el código aparecieron comportamientos que
parecen defectos o inconsistencias. **No se corrigió código**: el manual
describe el sistema tal como funciona hoy y, donde aplica, advierte al usuario.
Este archivo no forma parte del sitio publicado (está fuera de `docs/`).

Prioridad: 🔴 bloquea una tarea · 🟠 confunde o da datos incompletos · 🟡 cosmético.

## Clínico

| Prio | Módulo | Hallazgo |
|---|---|---|
| 🔴 | Firma Electrónica › Bandeja | El backend exige el PIN de firma pero la pantalla no tiene campo para ingresarlo: firmar desde la Bandeja siempre falla con "Ingresa tu PIN de firma.". El manual indica firmar con **Cerrar atención** dentro de la atención. |
| 🟠 | Firma Electrónica › Trazabilidad | Solo registra firmas hechas desde la Bandeja; las atenciones cerradas con **Cerrar atención** no aparecen. |
| 🔴 | Laboratorio / Imágenes | Órdenes de tipo Emergencia: el formulario no pide la admisión de emergencia, que es obligatoria → registrar esa orden siempre falla. |
| 🟠 | Emergencia › Atenciones | Al editar una atención, los diagnósticos agregados o quitados no se guardan (solo cuentan los del primer registro). |
| 🟡 | Emergencia › Admisiones | El icono de ojo (**Ver admisión**) apunta a una página inexistente. Estados `en_atencion`, `alta`, `fallecido`, `derivado` sin traducir. |
| 🟠 | Hospitalización › Interconsultas | Existen estados pendiente/programada/atendida pero no hay acción en pantalla para responder o atender una interconsulta. |
| 🟡 | Consulta Externa | **Dar de Alta** sigue visible con la atención firmada. "Citas de hoy pendientes de atender" (Bandeja electrónica) lista las citas *separadas*, no las confirmadas. |
| 🟠 | Ficha Covid (Consulta Externa) | La exportación CSV usa el permiso de Laboratorio → con solo Consulta Externa probablemente da error de permisos. |
| 🔴 | Varios (Servicio Social, Defunciones, Epidemiología, inscripción a Hemodiálisis, reserva de cupos, Reprogramaciones en bloque de M. Física, Solicitud Transfusional, TeleSalud › Formulario Solicitud) | Piden pegar el **identificador interno** (UUID) de paciente, empleado, cita, origen o diagnóstico, sin buscador. El usuario final no tiene forma práctica de obtenerlo. |
| 🟡 | Hemodiálisis | El cambio de estado del paciente se escribe a mano (texto libre), sin lista. |
| 🟡 | Medicina Física | Estado "cancelada" de sesión sin botón que lo asigne. |
| 🟡 | Salud Ambiental | No hay vista de detalle del certificado emitido; solo el PDF. |
| 🟡 | Banco de Sangre | Ninguna pantalla marca un donante como **Diferido**; estado "descartado" de componente nunca se asigna. |

## Farmacia, Caja y finanzas

| Prio | Módulo | Hallazgo |
|---|---|---|
| 🔴 | Facturación › Estado de Cuenta | La ruta `/app/caja/cuentas` exige el permiso *caja*; un perfil solo con *facturacion* no ve la opción del menú y es redirigido. (Verificado en `useHospitalAccess.ts`.) |
| 🟠 | Farmacia › Medicamentos / ICI / IDI / Kardex | Solo filtran por fechas (ignoran almacén y búsqueda); Kardex y Medicamentos devuelven los mismos datos; la tabla en pantalla tiene columnas que no corresponden y sale vacía. |
| 🟠 | Farmacia › Recetas | La búsqueda ignora las fechas; un fallo de dispensación no muestra mensaje. |
| 🟠 | Farmacia › Farmacotecnia | No se puede cambiar el estado de una orden desde la UI; campos sin etiqueta; sin mensajes de error. |
| 🟠 | Farmacia › Venta | La venta no se asocia al paciente, solo a un N.° de cuenta opcional. |
| 🟡 | Caja › Mi Caja | Fechas de apertura/cierre en UTC. |
| 🟠 | SIGARH › Seguros | El formulario pide RUC, Tipo, Cobertura, Contacto, Teléfono y Dirección pero solo se guardan nombre y estado. "Requiere FUA" no es visible ni editable. |
| 🟠 | SIGARH › Cajas | Se puede marcar **Abierta** a mano, lo que impide abrir turno en Mi Caja. |
| 🟠 | SIGARH › Tiempos Procedimientos | Con **Sin especialidad específica** el registro no se guarda (error de validación). |
| 🟠 | SIGARH › Paquetes | Editar un paquete existente probablemente falla por validación (deducido del código, no probado). |

## Acceso, administración y RR. HH.

| Prio | Módulo | Hallazgo |
|---|---|---|
| 🟠 | Sesión | Tras 30 min de inactividad se redirige siempre al login de Admin Central, también a usuarios del Portal Hospital y SIGARH. |
| 🟡 | Cabecera | **Buscar...** (Portal Hospital y SIGARH) y **Ayuda** (Portal Hospital) no hacen nada. Enlaces "Términos de uso" y "Privacidad" sin destino. |
| 🟡 | Login | Dos mensajes del servidor muestran "m?dulo" y "est?" (problema de codificación). |
| 🟠 | SIGARH › Usuarios | El panel dice "al menos 12 caracteres" pero el sistema exige 8. |
| 🟡 | SIGARH › Usuarios / Perfiles / Roles | **Eliminar** no borra: desactiva (cuenta hospitalaria) o rechaza. No hay "restablecer contraseña" (se edita **Nueva contrasena**). |
| 🟡 | SIGARH › Empleados | **Grupo Sanguíneo**, **Tipo de Trabajador** y **Modalidad** marcados con asterisco pero no se validan. |
| 🟡 | SIGARH › Justificaciones | El selector **Estado** al crear no tiene efecto (siempre Pendiente); la lista mezcla vacaciones y licencias sin columna de tipo. |
| 🟡 | Admin Central › Usuarios por hospital | Ofrece **Sin hospital** pero el backend lo rechaza. El rol **SIGARH** aparece en el selector de cuentas del Portal Hospital. |
| 🟡 | Admin Central › Auditoría | **Total Eventos** cuenta solo la página actual. |
| 🟡 | Auditoría / Seguridad (Portal Hospital) | Fechas en UTC. Estados, roles y módulos en minúsculas crudas (`no_asistio`, `en_proceso`). |
| 🟡 | Admisión | Crear/editar Programación Médica bloqueado/redirigido; "número de historia manual" marcado como no implementado; Mensajito no permite vincular paciente aunque el backend lo admite. |
| 🟡 | Gestión Cupos (Informes) | La lista de médicos se carga desde Procedimientos → vacía sin ese permiso. |
