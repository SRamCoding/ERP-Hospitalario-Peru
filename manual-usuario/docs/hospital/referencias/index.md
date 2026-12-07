# Referencias

El módulo **Referencias** gestiona las referencias de pacientes hacia otros establecimientos de salud: su generación a partir de una atención de emergencia, la respuesta del establecimiento destino (aceptada o rechazada) y el registro de la contrarreferencia cuando el paciente retorna.

**Ruta de menú:** Portal Hospital › Referencias
**Permiso necesario:** módulo *Referencias* habilitado en su perfil.

## Quién lo usa

- Personal de la oficina de referencias y contrarreferencias.
- Personal de emergencia que debe concretar la referencia de un paciente derivado por el médico.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Referencias](referencias.md) | Buscar referencias, generar referencias desde Emergencia, registrar la resolución y la contrarreferencia, descargar el comprobante y exportar el listado. |

## Flujo típico de punta a punta

```mermaid
stateDiagram-v2
    [*] --> enviada: Generar referencia
    enviada --> aceptada: Registrar resolución
    enviada --> rechazada: Registrar resolución
    enviada --> contrarreferida: Registrar contrarreferencia
    aceptada --> contrarreferida: Registrar contrarreferencia
    rechazada --> [*]
    contrarreferida --> [*]
```

1. **Origen.** Un médico firma una atención de emergencia con destino **Referencia** (vea [Atenciones de emergencia](../emergencia/atenciones.md)). El paciente queda pendiente en la cola [Emergencia › Referencias](../emergencia/referencias.md).
2. **Generar la referencia.** En **Referencias**, el personal pulsa **Admitir desde Emergencia**, elige al paciente, indica el establecimiento destino y el motivo, y pulsa **Generar referencia**. La referencia queda en estado **enviada** con su número correlativo.
3. **Resolución.** Cuando el establecimiento destino responde, se registra si la referencia fue **Aceptada por el destino** o **Rechazada**.
4. **Contrarreferencia.** Cuando el paciente retorna con el informe del establecimiento destino, se registra la contrarreferencia (fecha, profesional receptor, diagnóstico y resumen). La referencia queda **contrarreferida**.

La lista también muestra las referencias generadas desde Consulta Externa (origen **CONSULTA_EXTERNA**).
