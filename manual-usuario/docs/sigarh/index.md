# SIGARH

**SIGARH** es el portal de gestión interna del hospital. Reúne tres cosas:

1. **Recursos humanos**: la ficha de cada empleado, la asistencia, las
   justificaciones, vacaciones, licencias, papeletas y cambios de turno.
2. **Roles de turno**: la programación mensual del personal y su circuito de
   aprobación.
3. **Configuración del hospital**: infraestructura (consultorios, pisos, salas,
   camas), catálogos (medicamentos, exámenes, tarifas, seguros, cajas,
   diagnósticos) y la gestión de usuarios y permisos.

Lo que se configura aquí es lo que después usa el [Portal Hospital](../hospital/index.md).

## Primera configuración de un hospital

Si su hospital empieza a usar el sistema, este es el orden recomendado:

```mermaid
flowchart TD
    M["Mantenimiento<br/>departamentos, servicios, profesiones,<br/>tipos de trabajador, guardias"] --> RH["Recursos Humanos<br/>empleados y especialidades"]
    M --> INF["Infraestructura<br/>consultorios · pisos, salas y camas"]
    M --> CAT["Catálogos<br/>farmacia, financiera, laboratorio,<br/>imagenología, CIE-10"]
    RH --> US["Mantenimiento<br/>roles del sistema → perfiles → usuarios"]
    US --> PH["El personal ya puede<br/>trabajar en el Portal Hospital"]
    INF --> PH
    CAT --> PH
```

Vea el detalle en [Mantenimiento](mantenimiento/index.md), en particular la
sección sobre cómo dar acceso a un usuario.

## Grupos del menú

| Grupo | Contenido |
|---|---|
| [Escritorio](escritorio.md) | Página de inicio de SIGARH. |
| [Recursos Humanos](recursos-humanos/index.md) | Empleados, especialidades, feriados, asistencia, tolerancias y justificaciones. |
| [Movimientos](movimientos/index.md) | Vacaciones, licencias, cambios de turno y papeletas. |
| [Roles de Turno](roles-de-turno/index.md) | Creación de Roles, Roles Pendientes y Roles Aprobados. |
| [Infraestructura](infraestructura/index.md) | Catálogos de opciones y consultorios. |
| [Infraestructura Hospitalaria](infraestructura-hospitalaria/index.md) | Pisos, salas y camas. |
| [Config. Farmacia](config-farmacia/index.md) | Almacenes / farmacias y medicamentos e insumos. |
| [Config. Financiera](config-financiera/index.md) | Seguros, cajas y tarifario. |
| [Laboratorio](laboratorio/index.md) | Catálogo de exámenes de laboratorio. |
| [Imagenología](imagenologia/index.md) | Catálogo de exámenes de imagenología. |
| [Nutrición](nutricion/index.md) | Raciones del personal: registro, entrega, reportes y cambios de turno. |
| [General](general/index.md) | Diagnósticos CIE-10, paquetes y tiempos de procedimientos. |
| [Mantenimiento](mantenimiento/index.md) | Catálogos básicos, usuarios, roles del sistema y perfiles. |

!!! note "Lo que ve depende de su perfil"
    Cada grupo del menú solo aparece si su perfil incluye ese grupo o alguno de
    sus submódulos. Dentro de cada grupo solo se muestran las opciones que
    tiene concedidas.
