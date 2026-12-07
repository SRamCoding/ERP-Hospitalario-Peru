# Tramitar Licencia

Formulario para registrar la solicitud de licencia (ausencia autorizada) de un trabajador. La licencia queda **Pendiente** y se revisa en [Estado Licencia](estado-licencia.md).

**Ruta de menú:** Portal SIGARH › Movimientos › Tramitar Licencia
**Permiso necesario:** submódulo *Tramitar Licencia* del módulo *Movimientos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Tramitar Licencia** («Registra la solicitud de ausencia de un empleado») tiene dos secciones, **Empleado** y **Datos de la Licencia**, y un panel lateral con el resumen (empleado, DNI, días y **Estado inicial**: Pendiente).

## Tramitar una licencia

1. En la sección **Empleado** («Búscalo por DNI en el registro de personal»):
    1. Escriba el **DNI del empleado** (8 dígitos) y salga del campo.
    2. El sistema busca al trabajador en el registro de [Empleados](../recursos-humanos/empleados.md) y completa **Empleado** y **Cargo**.
2. En la sección **Datos de la Licencia**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Motivo** | Sí | Motivo del catálogo de [Motivos de Justificacion](../recursos-humanos/motivos-de-justificacion.md). |
| **N° de documento** | No | Número del memo o solicitud física (hasta 50 caracteres). |
| **Fecha de trámite** | No | Por defecto, hoy. |
| **Días** | — | Calculado (ambos extremos incluidos). No descuenta feriados ni fines de semana. |
| **Fecha inicio** | Sí | Primer día de la licencia. |
| **Fecha fin** | Sí | Último día. No puede ser anterior a la fecha de inicio. |
| **Documento sustentatorio (URL)** | No | Enlace al PDF o imagen del sustento. |
| **Detalle** | No | Información adicional. |

3. Haga clic en **Tramitar**. El sistema lo lleva a [Estado Licencia](estado-licencia.md), donde verá la licencia como **Pendiente**.

Para salir sin guardar, haga clic en **Cancelar**.

!!! note "Nota"
    La búsqueda por DNI se hace en el registro de Empleados del hospital, no en un servicio externo. Una licencia aprobada marca la asistencia del período como **Justificado**.

!!! tip "Consejo"
    El N° de documento es la trazabilidad ante auditoría: registre el memo o la solicitud física.

## Validaciones y mensajes frecuentes

- «Busca y selecciona un empleado por DNI» — escriba el DNI y salga del campo para cargar al trabajador.
- «No se encontró un empleado con DNI ...» — verifique el DNI o registre primero al trabajador.
- «El empleado está inactivo» — no se tramitan licencias para empleados inactivos.
- «El motivo es requerido» — elija un motivo.
- «Las fechas de inicio y fin son requeridas» — complete las fechas.
- «La fecha de fin no puede ser anterior a la de inicio» — corrija el período.
