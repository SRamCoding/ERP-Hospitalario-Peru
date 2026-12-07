# Cuentas

Muestra el estado de cuenta de un paciente: todos los cargos asociados a su número de cuenta, lo que ya se cobró y lo que queda pendiente. Es una pantalla de consulta; el cobro se hace en [Cobro por Paciente](cobro-por-paciente.md).

**Ruta de menú:** Portal Hospital › Caja › Cuentas
**Ruta alternativa:** Portal Hospital › Facturación › Estado de Cuenta
**Permiso necesario:** módulo *Caja* habilitado en su perfil.

!!! info "Cuentas y Estado de Cuenta son la misma pantalla"
    La opción **Estado de Cuenta** del menú **Facturación** abre exactamente esta misma pantalla (con el título **Caja · Cuentas**). Todo lo que se explica en esta página vale para ambas opciones del menú.

!!! warning "Importante"
    Por ahora, para abrir esta pantalla (por cualquiera de los dos menús) su perfil debe incluir el módulo *Caja*. Si su perfil solo tiene *Facturación*, la opción **Estado de Cuenta** no aparece en el menú y, si intenta entrar por enlace directo, el sistema lo devuelve al escritorio. Pida al administrador de SIGARH que agregue *Caja* a su perfil.

## Vista general de la pantalla

- Un buscador con el campo **Buscar por N.° de cuenta, DNI o apellido** y el botón **Buscar**.
- Debajo, la lista de cuentas encontradas como botones con el formato "N.° de cuenta · paciente · DNI".
- Al elegir una cuenta, el recuadro **Cuenta *número*** con el detalle de cargos.

## Consultar una cuenta

1. Escriba al menos 2 caracteres en **Buscar por N.° de cuenta, DNI o apellido**. Puede escribir el número de cuenta, el DNI, el nombre o los apellidos del paciente.
2. Haga clic en **Buscar**.
3. Haga clic en la cuenta que corresponde. Se muestran hasta 20 resultados.

El recuadro de la cuenta muestra:

- El nombre del paciente (o "Sin paciente identificado") y su historia clínica (**HC**).
- Una tabla de cargos:

| Columna | Contenido |
|---|---|
| **Origen** | **CONSULTA_EXTERNA**, **EMERGENCIA**, **LABORATORIO**, **IMAGEN** o **FARMACIA**. |
| **Descripción** | Detalle del cargo, por ejemplo "Farmacia · Venta …" o "Laboratorio · Movimiento …". |
| **Cargo S/** | Monto total del cargo. |
| **Cobrado S/** | Suma de los cobros vigentes de ese cargo. |
| **Pendiente S/** | Cargo − cobrado. |

- Debajo de la tabla, el **Total pendiente S/**.
- El botón **Cobrar esta cuenta**, que abre [Cobro por Paciente](cobro-por-paciente.md) con la cuenta ya cargada.

!!! warning "Cargos sin tarifa"
    Si un cargo de consulta externa o emergencia muestra "(sin tarifa configurada)" en rojo, su monto es S/ 0.00 porque no hay una tarifa registrada para ese servicio, especialidad o seguro. Avise al responsable del catálogo de tarifas. Puede revisar las tarifas en [Catálogo de Servicios](../fact-config/catalogo-servicios.md).

!!! note "Nota"
    Los cargos anulados en su módulo de origen (una cita cancelada, un movimiento de laboratorio o imagenología anulado, una venta de farmacia anulada) se muestran con monto 0.

## Validaciones y mensajes frecuentes

- "No se encontraron cuentas." — No hay cuentas con ese número, DNI o apellido. Revise lo escrito.
- "Esta cuenta no tiene cargos registrados." — La cuenta existe, pero ningún módulo registró cargos con ese número.
- "Registro no encontrado en este hospital" — El cargo no pertenece al hospital en el que inició sesión.
