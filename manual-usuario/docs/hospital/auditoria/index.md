# Auditoria

El módulo **Auditoria** permite revisar el registro de auditoría del hospital: quién hizo qué acción, sobre qué registro y cuándo, con los datos antes y después del cambio.

**Ruta de menú:** Portal Hospital › Auditoria
**Permiso necesario:** módulo *Auditoría* habilitado en su perfil.

!!! note "Nota"
    El módulo es **solo de consulta**. Los registros de auditoría los genera el propio sistema cuando los usuarios realizan acciones (por ejemplo, crear, anular o validar registros, o descargar una historia clínica en PDF). No se pueden crear, modificar ni borrar.

## ¿Quién usa este módulo?

- **Responsables de control interno y auditoría médica:** revisan las acciones realizadas sobre registros concretos.
- **Dirección y administradores del hospital:** obtienen una visión general de la actividad por módulo, acción y usuario.

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Auditoria](auditoria.md) | Buscar registros de auditoría uno por uno, ver el antes y el después de cada cambio y exportarlos a CSV. |
| [Auditoria General](auditoria-general.md) | Ver el mismo registro resumido: totales por módulo, por acción, por usuario y por día. |

Ambas pantallas muestran en la parte superior dos pestañas, **Auditoría** y **Auditoría General**, para pasar de una a otra.

## Flujo típico de trabajo

1. Abra [Auditoria General](auditoria-general.md) y elija el periodo para ver dónde se concentra la actividad.
2. Si algo llama la atención (por ejemplo, muchas anulaciones de un mismo usuario), vaya a la pestaña **Auditoría**.
3. Filtre por **Módulo**, **Acción**, **Usuario** o fechas y abra el detalle de cada registro.
4. Si necesita conservar la evidencia, use **Exportar CSV**.
