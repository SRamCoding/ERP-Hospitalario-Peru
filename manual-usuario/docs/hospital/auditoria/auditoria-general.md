# Auditoria General

Esta pantalla muestra el registro de auditoría del hospital de forma resumida: cuántas acciones hubo en un periodo y cómo se reparten por módulo, por acción, por usuario y por día.

**Ruta de menú:** Portal Hospital › Auditoria › Auditoria General
**Permiso necesario:** módulo *Auditoría* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Auditoría · Auditoría General**. En la cabecera está el botón **Actualizar**. Debajo están las pestañas **Auditoría** y **Auditoría General**.

**Filtro de periodo:** campos **Desde** y **Hasta**. Son opcionales: si los deja vacíos, se resume todo el registro. El resumen se recalcula apenas cambia una fecha; no hay botón **Buscar**.

Encima de los bloques se indica el total (por ejemplo, "1250 registros en el período").

| Bloque | Qué muestra |
|---|---|
| **Por módulo** | Cantidad de acciones por tipo de registro. Si no hay datos, aparece "Sin datos en este período." |
| **Por acción** | Cantidad por tipo de acción (crear, anular, validar, etc.). |
| **Por usuario (top 15)** | Los 15 usuarios con más acciones. |
| **Últimos 30 días** | Cantidad de acciones por día, para los 30 días más recientes del periodo elegido. |

Cada fila tiene una barra proporcional a su cantidad, para comparar a simple vista.

## Revisar la actividad de un periodo

1. Elija la fecha **Desde**.
2. Elija la fecha **Hasta**.
3. Revise los bloques. Para ver los registros individuales, pase a la pestaña **Auditoría** (vea [Auditoria](auditoria.md)).

!!! tip "Consejo"
    Los bloques se ordenan de mayor a menor. Un usuario o una acción con una barra mucho más larga que el resto puede merecer una revisión detallada en [Auditoria](auditoria.md).
