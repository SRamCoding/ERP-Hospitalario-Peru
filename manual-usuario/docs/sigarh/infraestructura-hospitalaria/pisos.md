# Pisos

Registra los niveles físicos del hospital (por ejemplo, "Segundo piso" o "Sótano"). Los pisos sirven para ubicar servicios, salas, camas y consultorios.

**Ruta de menú:** SIGARH › Infraestructura Hospitalaria › Pisos
**Permiso necesario:** módulo *Infraestructura Hospitalaria*, submódulo *Pisos*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Pisos** ("Niveles físicos del hospital"). Arriba a la derecha está el botón **Nuevo Piso**.

### Indicadores

| Indicador | Qué muestra |
|---|---|
| **Total Pisos** | Pisos registrados. |
| **Activos** | Pisos activos. |
| **Servicios** | Suma de servicios asociados a los pisos. |
| **Salas** | Suma de salas asociadas a los pisos. |

### Filtros

- Buscador **Buscar piso por nombre...**
- Botones **Todos**, **Activos** e **Inactivos**.
- Número de resultados y botón **Limpiar**.

### Tabla

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del piso. |
| **Orden** | Posición en los listados. |
| **Servicios** | Cantidad de servicios ubicados en el piso. |
| **Salas** | Cantidad de salas ubicadas en el piso. |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | **Editar** (lápiz) y **Eliminar** (papelera). |

## Crear un piso

1. Haga clic en **Nuevo Piso**.
2. Escriba el **Nombre del piso**.
3. Indique el **Orden de visualización**.
4. Opcionalmente agregue una **Descripcion** (ubicación o características).
5. Haga clic en **Crear Piso**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre del piso** | Sí | Máximo 100 caracteres. |
| **Orden de visualización** | No | Número entero desde 0. Es la posición en los listados y selectores, **no** el número físico del piso. |
| **Estado** (**Piso Activo**) | No | Encendido por defecto. |
| **Descripcion** | No | Texto libre. |

!!! note "Nota"
    Después de crear el piso, asígnele servicios desde SIGARH › Mantenimiento › Servicios. Las salas quedan vinculadas al piso a través de esos servicios.

## Editar un piso

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie los datos y haga clic en **Guardar Cambios**.

El **Resumen** lateral muestra también cuántos **Servicios** y **Salas** tiene el piso.

!!! info "Efecto en el Portal Hospital"
    El filtro por piso del [Panel de Camas](../../hospital/hospitalizacion/panel-camas.md) solo muestra los pisos activos. Si desactiva un piso, desaparece de ese filtro.

## Eliminar un piso

1. Haga clic en el icono de la papelera (**Eliminar**).
2. Confirme el mensaje "Eliminar el piso ...?".

!!! warning "Importante"
    Un piso con servicios, salas o consultorios asociados no se puede eliminar. Primero reasigne o elimine esos registros.

## Validaciones y mensajes frecuentes

- "El nombre del piso es requerido" — Complete el nombre.
- "El orden no puede ser negativo" — Use 0 o un número mayor.
- "No se puede eliminar: el piso tiene consultorios asociados." — Cambie el piso de esos consultorios en [Consultorios](../infraestructura/consultorios.md).
- "No se puede eliminar: el piso tiene N servicio(s) y N sala(s) asociados." — Reasigne los servicios (Mantenimiento › Servicios) y las [Salas](salas.md) a otro piso.
- "No se pudo cargar el piso" — Vuelva a la lista e inténtelo de nuevo.
