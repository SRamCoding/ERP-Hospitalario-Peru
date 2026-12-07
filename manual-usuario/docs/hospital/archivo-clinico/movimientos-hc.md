# Movimientos de H.C.

En esta pantalla se registra cada traslado de una historia clínica física (por ejemplo, del archivo a un consultorio y de regreso) y se consulta el historial de movimientos de cada historia.

**Ruta de menú:** Portal Hospital › Archivo Clinico › Movimientos de H.C.
**Permiso necesario:** módulo *Archivo Clínico* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Movimientos de historias clínicas**. Tiene los mismos filtros, tabla y botones que [Historias Clinicas](historias-clinicas.md). El registro de traslados se hace desde el panel de detalle que se abre con el botón **Ver**.

El panel de detalle muestra:

- En la cabecera: número de HC, nombre del paciente y **Ubicación actual**, con el botón **Cerrar detalle**.
- El formulario de traslado, con los campos **Nueva ubicación** y **Observación del traslado** y el botón **Registrar traslado**.
- El **Historial de movimientos**, con 20 movimientos por página, del más reciente al más antiguo.

| Columna del historial | Qué muestra |
|---|---|
| **Fecha y hora (Lima)** | Cuándo se registró el traslado, en hora de Perú. |
| **Origen** | Ubicación en la que estaba la historia. |
| **Destino** | Ubicación a la que se trasladó. |
| **Responsable** | Usuario que registró el traslado ("No registrado" si no se conoce). |
| **Observación** | Comentario del traslado, o "—" si no tiene. |

## Registrar un traslado

1. Busque la historia y haga clic en **Ver** en su fila.
2. En **Nueva ubicación**, escriba a dónde va la historia (por ejemplo, "Consultorio de medicina" o "Archivo").
3. Si lo desea, escriba detalles en **Observación del traslado** (por ejemplo, quién la recibió o el motivo).
4. Haga clic en **Registrar traslado**.
5. El sistema muestra "Traslado registrado correctamente.", actualiza la **Ubicación actual** y agrega el movimiento al historial.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nueva ubicación** | Sí | Lugar al que se traslada la historia. Máximo 50 caracteres. Debe ser distinta de la ubicación actual. |
| **Observación del traslado** | No | Detalles del traslado. Máximo 2000 caracteres. |

!!! note "Nota"
    No necesita indicar quién hace el traslado: el sistema registra como **Responsable** al usuario con el que inició sesión.

!!! tip "Consejo"
    Use siempre los mismos nombres para las ubicaciones (por ejemplo, siempre "Archivo" y no a veces "archivo central"). Así podrá encontrar fácilmente todas las historias de un lugar con el filtro **Ubicación actual**.

## Validaciones y mensajes frecuentes

- "La historia ya se encuentra en esa ubicación." — La **Nueva ubicación** es igual a la actual (sin importar mayúsculas o minúsculas). Escriba un destino distinto.
- "La ubicación debe contener entre 1 y 50 caracteres" — La ubicación está vacía o es demasiado larga.
- "Esta historia todavía no tiene traslados registrados." — La historia nunca se ha movido de su ubicación inicial.
- Si el historial no carga, aparece un mensaje de error con el botón **Reintentar**.
- El botón **Registrar traslado** permanece desactivado mientras **Nueva ubicación** esté vacía.
