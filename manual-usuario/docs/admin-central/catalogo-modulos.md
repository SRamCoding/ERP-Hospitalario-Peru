# Catálogo de módulos

El catálogo reúne todos los módulos del ERP (los del Portal Hospital y los de SIGARH). Desde aquí se activa o desactiva cada módulo a nivel de toda la plataforma: solo los módulos activos pueden asignarse a un hospital o a un nivel hospitalario.

**Ruta de menú:** Admin Central › Administración de módulos › Catálogo de módulos
**Permiso necesario:** cuenta del panel Admin Central. Para activar o desactivar se necesita una cuenta **sin** acceso de solo lectura.

## Vista general de la pantalla

La cabecera muestra el título **Catálogo de Módulos** ("Módulos disponibles en el ERP") y el botón **Refrescar**, que vuelve a cargar la lista.

Indicadores: **Total Módulos**, **Activos**, **Inactivos** y **App / SIGARH** (porcentaje de módulos que pertenecen al panel App).

### Filtros

- **Buscar módulo por nombre o código...**: filtra mientras escribe.
- Botones **Todos**, **Activos**, **Inactivos**, **App** y **SIGARH**, cada uno con su cantidad.
- Si hay filtros aplicados, el pie de la tabla muestra **Limpiar filtros**.

### Tabla

| Columna | Contenido |
|---|---|
| **Código** | Código interno del módulo. |
| **Nombre** | Nombre visible del módulo. |
| **Panel** | **Hospitalario** o **SIGARH**: portal donde se usa el módulo. |
| **Categoría** | **App** o **SIGARH**. |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | Ojo / ojo tachado (**Activar** / **Desactivar**). |

## Activar o desactivar un módulo

1. Busque el módulo en la tabla.
2. Pulse el ojo tachado (**Desactivar**) si está activo, o el ojo (**Activar**) si está inactivo.
3. El estado cambia al instante.

!!! warning "Importante"
    No se puede desactivar un módulo del que otro módulo **activo** depende de forma obligatoria. Primero desactive los módulos que dependen de él. Las dependencias se consultan en [Dependencias entre módulos](dependencias-modulos.md).

!!! note "Nota"
    Desactivar un módulo en el catálogo impide asignarlo a hospitales en adelante. Si un hospital ya lo tenía y se intenta guardar su lista de módulos, el sistema avisará que hay "Módulos inexistentes o inactivos".

## Estados

| Estado | Significado | Qué se puede hacer |
|---|---|---|
| **Activo** | El módulo puede asignarse a hospitales y niveles. | Desactivarlo (si ningún módulo activo depende de él obligatoriamente). |
| **Inactivo** | El módulo no puede asignarse. | Activarlo. |

## Validaciones y mensajes frecuentes

- "No se puede desactivar: ... depende(n) obligatoriamente de este módulo. Desactívalos primero." — desactive antes los módulos indicados, o elimine la dependencia.
- "No se pudo actualizar el estado" — inténtelo de nuevo; si persiste, avise al soporte técnico.
