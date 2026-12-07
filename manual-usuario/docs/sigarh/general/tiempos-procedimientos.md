# Tiempos Procedimientos

Registra los procedimientos que realiza el hospital y su duración estándar en minutos. Esta lista es el catálogo de procedimientos que usa el módulo Procedimientos del Portal Hospital.

**Ruta de menú:** SIGARH › General › Tiempos Procedimientos
**Permiso necesario:** módulo *General*, submódulo *Tiempos Procedimientos*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Tiempos de Procedimientos** ("Duración estándar por tipo de procedimiento"). Arriba a la derecha está el botón **Nuevo Tiempo**.

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del procedimiento. |
| **Código** | Código (o "—"). |
| **Especialidad** | Especialidad asociada (o "—"). |
| **Duración** | Minutos (por ejemplo, "30 min"). |
| **Activo** | Visto verde si está activo; aspa gris si no. |
| (última columna) | Enlace **Editar**. |

Si no hay registros, verá "No hay tiempos registrados".

## Registrar un procedimiento

1. Haga clic en **Nuevo Tiempo**.
2. Escriba el **Nombre del Procedimiento** y, si lo usa, el **Código**.
3. Indique la **Duración (minutos)**.
4. Elija la **Especialidad**.
5. Haga clic en **Guardar**. Para salir sin grabar, use **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre del Procedimiento** | Sí | Nombre que verá el personal en el Portal Hospital. |
| **Código** | No | Código interno. |
| **Duración (minutos)** | Sí | Por defecto 30. El selector avanza de 5 en 5 minutos. |
| **Especialidad** | Ver nota | Lista de especialidades registradas en Recursos Humanos › Especialidades. |
| **Activo** | No | Marcada por defecto. |

!!! warning "Importante"
    En la versión actual, si deja la opción **Sin especialidad específica**, el sistema no guarda el registro y muestra un error de validación. Elija una especialidad para poder guardar.

## Editar un procedimiento

1. Haga clic en **Editar** en la fila.
2. Cambie los datos.
3. Haga clic en **Guardar cambios**.

Para retirar un procedimiento del catálogo, desmarque **Activo** y guarde.

## Dónde se usa

Los procedimientos activos forman el catálogo del módulo Portal Hospital › [Procedimientos](../../hospital/procedimientos/index.md): se usan en [Asignaciones](../../hospital/procedimientos/asignaciones.md) y [Atenciones](../../hospital/procedimientos/atenciones.md), donde se muestra el nombre, el código y la duración.

## Validaciones y mensajes frecuentes

- "Error al guardar" o un mensaje de validación — Revise que el **Nombre del Procedimiento** esté completo, que haya elegido una **Especialidad** y que la duración no sea negativa.
