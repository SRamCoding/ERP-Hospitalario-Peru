# Portal Hospital

El **Portal Hospital** es donde el personal del hospital trabaja día a día:
admisión de pacientes, atención en consultorio y emergencia, hospitalización,
exámenes de apoyo al diagnóstico, farmacia, caja y los registros que el hospital
debe reportar al MINSA.

Se ingresa por la pantalla de acceso del hospital (ver
[Acceso al sistema](../primeros-pasos/acceso-al-sistema.md)). En la barra
lateral solo aparecen los módulos que su hospital tiene contratados **y** que
su perfil le permite usar (ver [Permisos y módulos](../primeros-pasos/permisos-y-modulos.md)).

## Recorrido del paciente por el sistema

```mermaid
flowchart LR
    A["Admisión<br/>paciente y cita"] --> CE["Consulta Externa<br/>triaje y atención"]
    A --> EM["Emergencia<br/>admisión, triaje y atención"]
    CE --> AP["Laboratorio · Imágenes<br/>Farmacia · Procedimientos"]
    EM --> AP
    CE --> HO["Hospitalización"]
    EM --> HO
    EM --> RF["Referencias"]
    AP --> CJ["Caja<br/>cuenta y cobro"]
    HO --> CJ
    CE --> FE["Firma Electrónica"]
    FE --> RP["HIS · SIS (FUA)<br/>Informes"]
```

## Módulos

### Atención al paciente

| Módulo | Para qué sirve |
|---|---|
| [Admisión](admision/index.md) | Registro de pacientes, programación médica, agendamiento y control de citas, altas. |
| [Consulta Externa](consulta-externa/index.md) | Confirmación de citas, triaje, atención médica con órdenes y firma. |
| [Emergencia](emergencia/index.md) | Admisión, triaje por prioridad, atención y destino del paciente de emergencia. |
| [Hospitalización](hospitalizacion/index.md) | Ingreso a cama, seguimiento, censo diario, interconsultas y consentimientos. |
| [Referencias](referencias/index.md) | Referencias de pacientes a otros establecimientos. |
| [TeleSalud](telesalud/index.md) | Solicitudes y seguimiento de teleconsultas. |

### Apoyo al diagnóstico y tratamiento

| Módulo | Para qué sirve |
|---|---|
| [Laboratorio](laboratorio/index.md) | Órdenes, cupos, toma de muestra y resultados. |
| [Imágenes](imagenes/index.md) | Estudios de imagenología, tickets e informes. |
| [Farmacia](farmacia/index.md) | Recetas, almacén, venta, farmacotecnia y reportes de stock. |
| [Procedimientos](procedimientos/index.md) | Programación y realización de procedimientos con consentimiento. |
| [Banco de Sangre](banco-sangre/index.md) | Donantes, tamizaje, componentes y solicitudes transfusionales. |
| [Hemodiálisis](hemodialisis/index.md) | Programa de pacientes y sesiones de hemodiálisis. |
| [Medicina Física](medicina-fisica/index.md) | Programas de rehabilitación, agenda y sesiones. |
| [Servicio Social](servicio-social/index.md) | Evaluación y gestión social del paciente. |

### Gestión económica

| Módulo | Para qué sirve |
|---|---|
| [Caja](caja/index.md) | Turnos de caja, cuentas del paciente, cobros y comprobantes (incluye **Facturación › Estado de Cuenta**). |
| [Fact - Config](fact-config/index.md) | Consulta de catálogos de bienes, insumos y servicios. |
| [SIS](sis/index.md) | Formato Único de Atención (FUA) y afiliaciones SIS. |

### Registros, vigilancia y reportes

| Módulo | Para qué sirve |
|---|---|
| [Archivo Clínico](archivo-clinico/index.md) | Historias clínicas físicas y electrónicas, préstamos y movimientos. |
| [Firma Electrónica](firma-electronica/index.md) | Bandeja de documentos por firmar y trazabilidad. |
| [HIS](his/index.md) | Reporte estadístico HIS-MINSA y envíos a la MicroRed. |
| [Epidemiología](epidemiologia/index.md) | Fichas de notificación obligatoria. |
| [Salud Ambiental](salud-ambiental/index.md) | Certificados de defunción. |
| [Informes](informes/index.md) | Reportes de gestión calculados con la información de los demás módulos. |

### Administración del hospital

| Módulo | Para qué sirve |
|---|---|
| [Seguridad](seguridad/index.md) | Consulta de cuentas de usuario del portal. |
| [General](general/index.md) | Consulta de servicios, diagnósticos CIE-10 y paquetes. |
| [Auditoría](auditoria/index.md) | Registro de quién hizo qué y cuándo. |

!!! note "¿Dónde se configuran estos módulos?"
    Los catálogos que usan estos módulos (consultorios, camas, medicamentos,
    exámenes, tarifas, seguros, cajas) y los usuarios y permisos se configuran
    en [SIGARH](../sigarh/index.md).
