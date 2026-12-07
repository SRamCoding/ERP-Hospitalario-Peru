# Programas

Configuración de los programas de terapia de Medicina Física (por ejemplo, Fisioterapia o Terapia Ocupacional).

**Ruta de menú:** Portal Hospital › Medicina Fisica › Programas
**Permiso necesario:** módulo *Medicina Fisica* habilitado en su perfil.

## Vista general de la pantalla

- **Nuevo programa:** formulario de creación.
- **Tabla** (con el total de programas), ordenada por nombre:

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del programa. |
| **Duración** | Duración de cada sesión en minutos. |
| **Tecnólogos** | Tecnólogos asignados al programa. |
| **Estado** | **Activo** o **Inactivo**. |
| (acción) | **Desactivar** o **Activar**. |

## Crear un programa

1. Complete el formulario **Nuevo programa**:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre** | Sí | Nombre del programa. No puede repetirse. |
| **Duración de sesión (min)** | Sí | Mínimo 5 minutos (por defecto, 30). Define el tamaño de cada cupo. |
| **Descripción** | No | Texto libre. |

2. Haga clic en **Crear programa**. Verá "Programa creado.".

## Activar o desactivar un programa

Haga clic en **Desactivar** (o **Activar**) en la fila del programa. Verá "Programa actualizado.".

## Validaciones y mensajes frecuentes

- "Ya existe un programa con ese nombre".
- "duracion_sesion_minutos debe ser al menos 5".
- "Programa no encontrado".

## Consejos

!!! tip "Consejo"
    Después de crear el programa, asígnele tecnólogos en [Tecnologo por Programa](tecnologo-por-programa.md). Sin tecnólogos asignados no se pueden crear programaciones para ese programa.
