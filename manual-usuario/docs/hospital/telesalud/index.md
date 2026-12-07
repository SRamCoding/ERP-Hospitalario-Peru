# TeleSalud

El módulo **TeleSalud** acompaña la atención a distancia del hospital: recibe las solicitudes de teleconsulta de los pacientes, las enlaza con una cita virtual, muestra las teleconsultas del día y ofrece estadísticas y una guía rápida de la normativa.

**Ruta de menú:** Portal Hospital › TeleSalud
**Permiso necesario:** módulo *Telesalud* habilitado en su perfil.

!!! info "Normativa"
    La cabecera del módulo cita la **Ley N.° 30421** (Ley Marco de Telesalud) y la **Ley N.° 31166** (Ley de Telesalud). Vea [Guia Rapida MINSA](guia-rapida-minsa.md).

## ¿Quién usa este módulo?

- **Personal de admisión o coordinación de telesalud:** registra las solicitudes de teleconsulta, las programa o las rechaza.
- **Médicos y coordinadores:** revisan las teleconsultas del día en el **Monitor**.
- **Jefaturas y Estadística:** consultan el **Resumen Teleconsultas**.

## Cómo se relaciona con Consulta Externa

En el sistema, una teleconsulta es una cita de Consulta Externa sobre una **programación médica con modalidad VIRTUAL**. TeleSalud no crea programaciones ni citas: las toma de Consulta Externa y las filtra. La atención se registra y se firma igual que una atención presencial.

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Resumen Teleconsultas](resumen-teleconsultas.md) | Citas virtuales, teleconsultas firmadas y tasa de no asistencia de un rango de fechas. |
| [Guia Rapida MINSA](guia-rapida-minsa.md) | Marco legal, modalidades de telesalud y lista de verificación operativa. |
| [Formulario Solicitud](formulario-solicitud.md) | Registrar solicitudes de teleconsulta y programarlas o rechazarlas. |
| [Monitor](monitor.md) | Teleconsultas programadas para hoy y su estado. |
| [Medicos](medicos.md) | Médicos que tienen o tuvieron programaciones virtuales. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Registrar solicitud<br/>estado pendiente] --> B[Crear la cita en Consulta Externa<br/>sobre programación VIRTUAL]
    B --> C[Programar la solicitud<br/>con esa cita]
    A --> R[Rechazar con motivo]
    C --> D[Seguir el día en Monitor]
    D --> E[Médico atiende y firma<br/>la atención]
    E --> F[Resumen Teleconsultas]
```

1. Registre la solicitud del paciente en [Formulario Solicitud](formulario-solicitud.md). Queda **pendiente**.
2. Cree la cita del paciente en Consulta Externa, en una programación con modalidad **VIRTUAL**.
3. Vuelva a la solicitud y prográmela indicando esa cita. Queda **programada**. Si no procede, recházela indicando el motivo.
4. El día de la cita, siga las teleconsultas en el [Monitor](monitor.md).
5. El médico registra y firma la atención como cualquier atención de Consulta Externa.
6. Revise los resultados del periodo en [Resumen Teleconsultas](resumen-teleconsultas.md).
