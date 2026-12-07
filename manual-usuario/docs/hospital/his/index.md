# HIS

El módulo **HIS** (Sistema de Información en Salud) reúne las atenciones firmadas del hospital en el formato estadístico del HIS-MINSA y permite llevar el control de los envíos mensuales de esa información a la MicroRed.

**Ruta de menú:** Portal Hospital › HIS
**Permiso necesario:** módulo *HIS* habilitado en su perfil.

## ¿Quién usa este módulo?

- **Personal de Estadística e Informática:** genera el reporte HIS de un rango de fechas, lo descarga en CSV y registra los envíos de cada mes.
- **Jefaturas y coordinadores:** revisan qué periodos ya se enviaron y cuántos registros tuvo cada uno.

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Registro HIS de la MicroRed](registro-microred.md) | Registrar el envío de cada periodo (mes) como borrador y marcarlo como enviado. |
| [Formato HIS](formato-his.md) | Consultar y descargar en CSV las atenciones firmadas de un rango de fechas, una fila por diagnóstico. |

## De dónde salen los datos

El módulo HIS no tiene formularios de atención propios: toma automáticamente las atenciones que los médicos ya **firmaron** en:

- **Consulta Externa** (Registro de atenciones).
- **Emergencia** (Atenciones).

Una atención que todavía está en borrador no aparece en el HIS. Si a un paciente le falta un dato (por ejemplo, el diagnóstico o el distrito), corríjalo en el módulo de origen.

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Médicos firman atenciones<br/>en C. Externa y Emergencia] --> B[Formato HIS:<br/>revisar el rango y descargar CSV]
    B --> C[Registro HIS de la MicroRed:<br/>registrar borrador del periodo]
    C --> D[Entregar la información<br/>a la MicroRed]
    D --> E[Marcar enviado]
```

1. Al cierre del mes, abra [Formato HIS](formato-his.md), elija el rango del mes y revise las atenciones.
2. Descargue el archivo con el botón **CSV**.
3. En [Registro HIS de la MicroRed](registro-microred.md), registre el periodo con **Nuevo envío** (queda como **borrador**).
4. Después de entregar la información a la MicroRed, haga clic en **Marcar enviado**.
