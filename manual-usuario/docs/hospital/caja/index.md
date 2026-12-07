# Caja

El módulo **Caja** registra los pagos de los pacientes. Reúne en una cuenta todos los cargos del paciente (consultas, emergencia, laboratorio, imágenes y ventas de farmacia), permite cobrarlos dentro de un turno de caja y emite un comprobante interno en PDF.

**Ruta de menú:** Portal Hospital › Caja
**Permiso necesario:** módulo *Caja* habilitado en su perfil.

!!! info "Facturación › Estado de Cuenta"
    La opción **Estado de Cuenta** del menú **Facturación** abre la misma pantalla que Caja › **Cuentas**. Por ahora requiere que su perfil incluya también el módulo *Caja*. Vea [Cuentas](cuentas.md).

Las cuatro pantallas tienen el título **Caja · *nombre de la opción*** y, debajo, pestañas para pasar de una a otra: **Mi Caja**, **Cuentas**, **Cobro por Paciente** y **Comprobantes de Pago**.

## Quién lo usa

- **Cajeros**: abren y cierran su turno, cobran y anulan cobros.
- **Personal de facturación**: consulta el estado de cuenta de los pacientes.
- **Supervisores**: revisan y exportan los comprobantes emitidos.

## Submódulos

| Opción del menú | Para qué sirve | Página del manual |
|---|---|---|
| **Mi Caja** | Abrir y cerrar el turno de caja, ver el resumen de cobros. | [Mi Caja](mi-caja.md) |
| **Cuentas** | Consultar el estado de cuenta de un paciente: cargos, cobrado y pendiente. | [Cuentas](cuentas.md) |
| **Cobro por Paciente** | Cobrar los cargos pendientes de una cuenta. | [Cobro por Paciente](cobro-por-paciente.md) |
| **Comprobantes de Pago** | Buscar, ver, reimprimir y anular cobros; exportar a CSV. | [Comprobantes de Pago](comprobantes-pago.md) |

## De dónde salen los cargos

Una cuenta se identifica por su **número de cuenta**. El sistema arma la cuenta con los registros de otros módulos que tienen ese número:

| Origen | Cargo | Monto |
|---|---|---|
| **CONSULTA_EXTERNA** | Cita de consulta externa. | Tarifa del catálogo de servicios para consulta externa según especialidad y seguro. |
| **EMERGENCIA** | Admisión de emergencia. | Tarifa del catálogo de servicios para emergencia según seguro. |
| **LABORATORIO** | Movimiento de laboratorio. | Suma de los exámenes registrados. |
| **IMAGEN** | Movimiento de imagenología. | Suma de los estudios registrados. |
| **FARMACIA** | Venta de farmacia. | Total de la venta. |

Las tarifas se consultan en [Catálogo de Servicios](../fact-config/catalogo-servicios.md).

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Mi Caja<br/>Abrir turno] --> B[Cuentas<br/>revisar saldo]
    B --> C[Cobro por Paciente<br/>Registrar cobro]
    C --> D[Comprobante PDF]
    C --> E[Comprobantes de Pago<br/>consultar / anular]
    E --> F[Mi Caja<br/>Cerrar turno]
```

1. Al iniciar su jornada, el cajero abre su turno en **Mi Caja**.
2. El paciente llega con su número de cuenta (o con su DNI). El cajero busca la cuenta en **Cobro por Paciente** (o la revisa antes en **Cuentas**).
3. El cajero marca los cargos a cobrar, elige la forma de pago y hace clic en **Registrar cobro**.
4. Descarga el **Comprobante PDF** y lo entrega al paciente.
5. Si se equivocó, anula el cobro en **Comprobantes de Pago** mientras su turno siga abierto.
6. Al terminar, cuenta el efectivo y cierra el turno en **Mi Caja**. El sistema calcula la diferencia.

!!! note "Nota"
    Para cobrar es obligatorio tener un turno abierto. Las pantallas **Cuentas** y **Comprobantes de Pago** se pueden consultar sin turno abierto.
