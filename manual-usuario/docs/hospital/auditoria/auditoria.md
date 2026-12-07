# Auditoria

En esta pantalla se buscan los registros de auditoría del hospital uno por uno y se revisa qué cambió en cada acción.

**Ruta de menú:** Portal Hospital › Auditoria › Auditoria
**Permiso necesario:** módulo *Auditoría* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Auditoría · Auditoría**. En la cabecera están los botones **Actualizar** y **Exportar CSV**. Debajo están las pestañas **Auditoría** y **Auditoría General**.

**Filtros** (todos opcionales):

| Filtro | Descripción |
|---|---|
| **Módulo** | Lista con los tipos de registro que tienen auditoría en el hospital, o **Todos**. |
| **Acción** | Parte del nombre de la acción, por ejemplo "crear", "anular" o "validar". |
| **Usuario** | Parte del nombre del usuario que hizo la acción. |
| **Buscar (id, descripción)** | Palabras de la descripción o parte del identificador del registro. Con varias palabras se muestran los registros que contienen todas. |
| **Desde** / **Hasta** | Rango de fechas. |

Botones: **Buscar** aplica los filtros; **Limpiar** los borra y vuelve a buscar.

**Tabla de resultados** (encima se indica el total, por ejemplo "350 registros"; 20 por página, del más reciente al más antiguo):

| Columna | Qué muestra |
|---|---|
| **Fecha (UTC)** | Fecha y hora de la acción en hora universal (UTC). En Perú son 5 horas menos. |
| **Usuario** | Quién realizó la acción. |
| **Módulo** | Tipo de registro afectado. |
| **Acción** | Acción realizada. |
| **Registro** | Primeros caracteres del identificador del registro afectado. |
| (sin título) | Icono del ojo (Ver detalle). |

Use **Anterior** y **Siguiente** para cambiar de página. Si no hay resultados, aparece "Sin registros."

## Buscar acciones

1. Complete los filtros que necesite.
2. Haga clic en **Buscar**.
3. Revise la tabla y cambie de página si es necesario.

## Ver el detalle de un registro

1. Haga clic en el icono del ojo (Ver detalle) en la fila.
2. Debajo de la tabla se abre un panel con el módulo y la acción, el usuario, la fecha (UTC), el identificador completo del registro y, si existe, la descripción.
3. Compare las columnas:
    - **Antes:** los datos del registro antes de la acción. Si fue una creación, aparece "Sin estado previo (creación)."
    - **Después:** los datos del registro después de la acción.
4. Haga clic en **Cerrar** para ocultar el detalle.

## Exportar a CSV

1. Complete los filtros con los criterios que quiera exportar.
2. Haga clic en **Exportar CSV** (en la cabecera).
3. Se descarga el archivo `auditoria.csv` con la fecha, el usuario, el módulo, el identificador del registro, la acción y la descripción.

!!! warning "Importante"
    La exportación usa los valores escritos en los filtros en ese momento, aunque todavía no haya hecho clic en **Buscar**. Revise los filtros antes de exportar.

## Validaciones y mensajes frecuentes

- "Acote los filtros: el reporte admite hasta 10000 registros" — La exportación tendría más de 10 000 filas. Reduzca el rango de fechas o agregue más filtros.
- "Registro de auditoría no encontrado en este hospital" — El registro ya no está disponible. Haga clic en **Actualizar**.
- "No se pudo completar la operación." — Vuelva a intentarlo.
