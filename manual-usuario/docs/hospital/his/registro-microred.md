# Registro HIS de la MicroRed

En esta pantalla se lleva el control de los envíos de la información HIS a la MicroRed: un registro por periodo (mes), que primero se guarda como borrador y luego se marca como enviado.

**Ruta de menú:** Portal Hospital › HIS › Registro HIS de la MicroRed
**Permiso necesario:** módulo *HIS* habilitado en su perfil.

## Vista general de la pantalla

En la cabecera está el botón **Nuevo envío**. Debajo, la tabla de envíos indica cuántos hay (por ejemplo, "6 envíos"), ordenados del periodo más reciente al más antiguo.

| Columna | Qué muestra |
|---|---|
| **Periodo** | Mes del envío, en formato AAAA-MM (por ejemplo, 2026-09). |
| **Rango** | Fechas desde y hasta que abarca el envío. |
| **Registros** | Cantidad de filas HIS (atenciones firmadas por diagnóstico) del rango. |
| **Estado** | **borrador** o **enviado**. |
| **Fecha de envío** | Cuándo se marcó como enviado, o "—". |
| (sin título) | Botón **Marcar enviado**, solo en los envíos en borrador. |

Si todavía no hay envíos, aparece "No hay envíos registrados todavía."

## Registrar un nuevo envío

1. Haga clic en **Nuevo envío**. Se abre el formulario **Nuevo envío HIS**.
2. Complete los campos.
3. Haga clic en **Registrar borrador**.
4. El sistema muestra "Envío registrado como borrador." y el envío aparece en la tabla con estado **borrador**. El sistema calcula automáticamente la cantidad de **Registros** del rango.

Para cerrar el formulario sin guardar, haga clic en **Cerrar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Periodo (AAAA-MM)** | Sí | Año y mes del envío, por ejemplo 2026-09. Solo puede existir un envío por periodo. |
| **Desde** | Sí | Primer día del rango. Por defecto, el primer día del mes actual. |
| **Hasta** | Sí | Último día del rango. Por defecto, hoy. No puede ser anterior a **Desde**. |
| **Observaciones** | No | Comentarios sobre el envío. Máximo 2000 caracteres. |

## Marcar un envío como enviado

1. Ubique el envío en estado **borrador**.
2. Haga clic en **Marcar enviado**.
3. El sistema muestra "Envío marcado como enviado.", cambia el estado a **enviado** y registra la **Fecha de envío**.

!!! note "Nota"
    Al marcar como enviado, el sistema vuelve a contar los **Registros** del rango, porque pudieron firmarse más atenciones desde que se creó el borrador. La cifra final es la del momento del envío.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **borrador** | El periodo está registrado, pero todavía no se entregó a la MicroRed. | **Marcar enviado**. |
| **enviado** | La información del periodo ya se entregó. | Solo consulta. No se puede volver a borrador. |

## Validaciones y mensajes frecuentes

- "Ya existe un envío registrado para el periodo AAAA-MM" — Ese mes ya tiene un envío. Revise la tabla; no se puede registrar dos veces el mismo periodo.
- "La fecha hasta no puede ser anterior a la fecha desde" — Corrija el rango de fechas.
- Si el **Periodo** no tiene el formato AAAA-MM (por ejemplo, "2026-9" o "09-2026"), el formulario no se envía. Escriba el año con 4 dígitos, un guion y el mes con 2 dígitos.
- "Este envío ya fue marcado como enviado" — Otra persona ya lo marcó. Actualice la pantalla.
- "Envío no encontrado" — El envío ya no está disponible. Actualice la pantalla.
