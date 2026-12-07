---
hide:
  - navigation
---

# Manual de usuario — ERP Hospitalario

Bienvenido al manual de usuario del **ERP Hospitalario**, el sistema web para la
gestión clínica, administrativa y de recursos humanos de hospitales.

Este manual explica, pantalla por pantalla, cómo usar cada módulo del sistema:
qué hace, cómo llegar a él desde el menú, qué datos pide y qué significa cada
estado o mensaje.

## ¿Por dónde empiezo?

<div class="grid cards" markdown>

-   :material-rocket-launch:{ .lg .middle } **Primeros pasos**

    ---

    Cómo ingresar al sistema, moverse por el menú, usar tablas y formularios,
    y por qué ve (o no ve) ciertos módulos.

    [:octicons-arrow-right-24: Empezar aquí](primeros-pasos/index.md)

-   :material-hospital-building:{ .lg .middle } **Portal Hospital**

    ---

    Módulos de atención y gestión del hospital: Admisión, Consulta Externa,
    Emergencia, Hospitalización, Laboratorio, Farmacia, Caja y más.

    [:octicons-arrow-right-24: Ver módulos](hospital/index.md)

-   :material-account-group:{ .lg .middle } **SIGARH**

    ---

    Recursos humanos, roles de turno, infraestructura, catálogos y
    configuración del hospital, usuarios y permisos.

    [:octicons-arrow-right-24: Ver SIGARH](sigarh/index.md)

-   :material-shield-crown:{ .lg .middle } **Admin Central**

    ---

    Administración global de la plataforma: hospitales, módulos contratados,
    niveles hospitalarios, administradores, reportes y auditoría.

    [:octicons-arrow-right-24: Ver Admin Central](admin-central/index.md)

</div>

## Los tres portales en una imagen

```mermaid
flowchart LR
    AC["Admin Central<br/>(equipo de la plataforma)"] -- "crea el hospital y<br/>habilita módulos" --> SG
    SG["SIGARH<br/>(RR.HH. y configuración<br/>del hospital)"] -- "configura catálogos,<br/>empleados, usuarios y roles" --> PH
    PH["Portal Hospital<br/>(personal asistencial<br/>y administrativo)"]
```

1. **Admin Central** registra cada hospital, define su nivel y los módulos que
   tiene contratados.
2. **SIGARH** es donde cada hospital configura su infraestructura (consultorios,
   pisos, salas, camas), sus catálogos (medicamentos, exámenes, tarifas,
   seguros), su personal y los usuarios con sus permisos.
3. **Portal Hospital** es donde el personal trabaja día a día con los pacientes.

!!! tip "Use el buscador"
    En la parte superior de este manual hay un buscador. Escriba el nombre de
    una pantalla, un botón o un mensaje de error para ir directo a la página
    que lo explica.

## Convenciones de este manual

| Convención | Significado |
|---|---|
| **Guardar** | Texto tal como aparece en el sistema (botón, menú, campo, pestaña). |
| Portal Hospital › Admisión › Pacientes | Ruta de menú para llegar a una pantalla. |
| !!! tip | Consejo práctico. |
| !!! warning | Algo que conviene revisar antes de continuar, o una acción que no se puede deshacer. |
| !!! info "Normativa" | Referencia a la norma (MINSA, SUSALUD, leyes) en la que se basa la pantalla. |

!!! note "Lo que ve puede variar"
    Cada hospital tiene contratados distintos módulos y cada usuario tiene un
    perfil con permisos propios. Si una opción descrita aquí no aparece en su
    menú, revise [Permisos y módulos](primeros-pasos/permisos-y-modulos.md).
