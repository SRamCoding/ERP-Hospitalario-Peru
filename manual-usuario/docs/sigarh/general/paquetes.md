# Paquetes

Registra paquetes de procedimientos y servicios que el hospital ofrece con un precio total.

**Ruta de menú:** SIGARH › General › Paquetes
**Permiso necesario:** módulo *General*, submódulo *Paquetes*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Paquetes** ("Paquetes de procedimientos y servicios"). Arriba a la derecha está el botón **Nuevo Paquete**.

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del paquete. |
| **Código** | Código (o "—"). |
| **Precio Total (S/.)** | Precio con dos decimales. |
| **Activo** | Visto verde si está activo; aspa gris si no. |
| (última columna) | Enlace **Editar**. |

Si no hay paquetes, verá "No hay paquetes registrados".

## Registrar un paquete

1. Haga clic en **Nuevo Paquete**.
2. Complete los datos.
3. Haga clic en **Guardar**. Para salir sin grabar, use **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre del Paquete** | Sí | Nombre del paquete. |
| **Código** | No | Código interno. |
| **Precio Total (S/.)** | No | Número igual o mayor que 0 (por defecto 0). |
| **Descripción** | No | Qué incluye el paquete. |
| **Activo** | No | Marcada por defecto. Solo los paquetes activos se muestran en el Portal Hospital. |

## Editar un paquete

1. Haga clic en **Editar** en la fila del paquete.
2. Cambie los datos.
3. Haga clic en **Guardar cambios**.

!!! warning "Importante"
    En la versión actual, al guardar cambios de un paquete existente el sistema puede responder con un error de validación y no grabar los cambios. Si le ocurre, comuníquelo al área de soporte.

## Dónde se usa

Los paquetes activos se consultan en Portal Hospital › General › [Paquetes](../../hospital/general/paquetes.md).

## Validaciones y mensajes frecuentes

- "Error al guardar" — Revise que el **Nombre del Paquete** esté completo y el precio no sea negativo.
- "Error al cargar los paquetes" / "Error al cargar el paquete" — Recargue la página.
