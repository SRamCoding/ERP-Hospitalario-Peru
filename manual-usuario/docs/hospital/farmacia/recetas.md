# Recetas

Muestra las recetas emitidas por los médicos en Consulta Externa. Desde aquí la farmacia dispensa los medicamentos y puede imprimir la receta en PDF para entregarla al paciente.

**Ruta de menú:** Portal Hospital › Farmacia › Recetas
**Permiso necesario:** módulo *Farmacia* habilitado en su perfil.

## Vista general de la pantalla

En la parte superior hay una barra de búsqueda:

- Un cuadro de texto **Documento, receta o producto**: busca por número de receta, DNI del paciente o apellido paterno.
- Dos campos de fecha. En esta pantalla no se usan para filtrar.
- El botón **Buscar**.

La tabla muestra las recetas más recientes primero (hasta 200):

| Columna | Contenido |
|---|---|
| **Receta** | Número de la receta. |
| **Paciente** | Nombre completo del paciente. |
| **Documento** | DNI del paciente. |
| **Servicio** | Servicio donde se hizo la atención. |
| **Estado** | Situación de la receta (vea [Estados](#estados)). |
| **Acciones** | Botones **Detalle** y **PDF**. |

Si no hay resultados verá el mensaje "No hay registros con estos filtros."

## Buscar una receta

1. Escriba el número de receta, el DNI o el apellido paterno del paciente en **Documento, receta o producto**.
2. Haga clic en **Buscar**.

## Dispensar una receta

1. En la fila de la receta, haga clic en **Detalle**. Se abre la ventana **Detalle** con el número y el estado de la receta.
2. En **Farmacia que dispensa**, seleccione la farmacia que entregará los medicamentos.
3. Cada medicamento aparece como "código · nombre (prescrito: cantidad)". En el cuadro de la derecha escriba la cantidad que entregará ahora. Puede entregar menos de lo prescrito o dejar en 0 los medicamentos que no entregará.
4. Haga clic en **Dispensar por FEFO**. El botón se activa solo cuando eligió la farmacia.

El sistema descuenta el stock automáticamente usando el criterio **FEFO** (primero en vencer, primero en salir):

- Toma primero los lotes de la farmacia elegida con la fecha de vencimiento más próxima.
- No usa lotes vencidos ni lotes sin stock.
- Si un lote no alcanza, completa la cantidad con el siguiente lote.

Cada dispensación queda registrada como una salida de farmacia con el concepto **DISPENSACION**. Puede verla en **Salida Farmacia**.

Si la dispensación se registra, la ventana se cierra y la tabla se actualiza con el nuevo estado de la receta. Si escribió 0 en todos los medicamentos, no ocurre nada.

!!! warning "Importante"
    No se puede dispensar más de lo prescrito, sumando todas las entregas anteriores de la misma receta. Tampoco se registra la dispensación si la farmacia elegida no tiene stock suficiente, vigente y disponible de algún medicamento. En esos casos la ventana **Detalle** permanece abierta y la receta no cambia de estado: revise las cantidades o elija otra farmacia.

## Imprimir la receta en PDF

Puede hacerlo de dos formas:

- En la tabla, haga clic en **PDF** en la fila de la receta.
- En la ventana **Detalle**, haga clic en **Imprimir / PDF**.

El PDF se abre en una pestaña nueva del navegador, desde donde puede imprimirlo o guardarlo. Es una hoja A4 con:

- **Encabezado:** logo y nombre del hospital, el título **RECETA MÉDICA** y el número de receta.
- **Datos del paciente:** nombre, **Edad**, **DNI**, **Código del asegurado** e **Historia clínica**.
- **Atención clínica:** **Atención** (Consulta externa), **Especialidad**, códigos **CIE-10** y **Diagnóstico**.
- **Prescripción:** tabla con **Medicamento / DCI**, **Presentación**, **Cantidad**, **Dosis**, **Vía**, **Frecuencia** y **Duración**.
- **Pie de página:** **Médico**, **CMP/CEP**, **Fecha de atención**, **Válido hasta** y un espacio para **Sello / Firma / Col. Profesional**.

Si el médico escribió indicaciones para algún medicamento, el PDF agrega una página **RECETA MÉDICA · INDICACIONES** con las secciones **Indicaciones de farmacia** e **Instrucciones adicionales**, pensada para entregarla al paciente.

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **pendiente** | La receta aún no se ha dispensado. | Dispensar e imprimir. |
| **parcial** | Se entregó solo una parte de lo prescrito. | Dispensar el saldo restante e imprimir. |
| **despachada** | Se entregó todo lo prescrito. | Imprimir. |
| **anulada** | La receta fue anulada. | Solo consulta. |

## Validaciones y mensajes frecuentes

- "No se pudo generar el PDF de la receta": el PDF no pudo generarse. Intente de nuevo. Si el problema sigue, comuníquese con soporte.
- "No hay registros con estos filtros.": ninguna receta coincide con la búsqueda. Revise el número, DNI o apellido escrito.

## Consejos

!!! tip "Consejo"
    Antes de dispensar, revise el stock disponible en [Saldos y existencias](saldos-existencias.md) filtrando por la farmacia que va a usar.
