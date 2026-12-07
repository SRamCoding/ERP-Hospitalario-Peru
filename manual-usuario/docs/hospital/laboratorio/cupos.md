# Cupos

Define cuántas atenciones de laboratorio (movimientos) se pueden agendar en cada fecha. Sin cupos registrados para un día, no se puede agendar ninguna atención en esa fecha.

**Ruta de menú:** Portal Hospital › Laboratorio › Cupos
**Permiso necesario:** módulo *Laboratorio* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Laboratorio · Cupos**. En la cabecera están **Actualizar** y **Agregar**.

- Filtro: **Fecha**. Pulse **Buscar** para ver solo esa fecha o **Limpiar** para ver todas.
- La tabla muestra las fechas configuradas, de la más reciente a la más antigua:

| Columna | Contenido |
|---|---|
| **Fecha** | Día configurado. |
| **Cupos** | Total de atenciones permitidas. |
| **Reservados** | Movimientos ya agendados ese día que no están anulados. |
| **Disponibles** | Cupos menos reservados. |
| **Registrado por** | Último usuario que guardó el cupo. |

En **Acciones**, el icono del lápiz (Editar) abre el registro para modificarlo.

## Registrar cupos para una fecha

1. Pulse **Agregar**. Se abre **Registrar / editar cupos**.
2. Complete:

    | Campo | Obligatorio | Descripción |
    |---|---|---|
    | **Fecha** | Sí | Día a configurar. Por defecto, hoy. |
    | **Cupos** | Sí | Número de atenciones (0 a 10000). |

3. Pulse **Guardar**. Aparece "Cupos guardados."

## Modificar los cupos de una fecha

1. Pulse el icono del lápiz (Editar) en la fila.
2. Cambie **Cupos**. La **Fecha** no se puede cambiar.
3. Pulse **Guardar**.

## Cómo se consumen y liberan los cupos

- Cada movimiento agendado en [Movimientos](movimientos.md) ocupa un cupo de su **Fecha realiza**.
- Si un movimiento se anula, su cupo se libera.
- Si se edita un movimiento y se cambia la fecha, se verifica que la nueva fecha tenga cupo.

## Validaciones y mensajes frecuentes

- "Ya existe un registro para esta fecha; utilice Editar" — La fecha ya tiene cupos; use el icono del lápiz.
- "No puede reducir los cupos por debajo de las reservas activas" — Ya hay más movimientos agendados que el número que intenta poner.
- "Cupo no encontrado" — Intentó editar una fecha que no existe; regístrela con **Agregar**.

!!! tip "Consejo"
    Registre los cupos de la semana con anticipación para que el personal pueda agendar sin interrupciones.
