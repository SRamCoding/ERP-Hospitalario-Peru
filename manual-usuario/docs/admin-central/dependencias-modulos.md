# Dependencias entre módulos

Una dependencia indica que un módulo necesita que otro módulo esté activo para funcionar (por ejemplo, laboratorio requiere admisión). El sistema usa estas reglas al asignar módulos a un hospital y al desactivar módulos del catálogo.

**Ruta de menú:** Admin Central › Administración de módulos › Dependencias entre módulos
**Permiso necesario:** cuenta del panel Admin Central. Para agregar o eliminar dependencias se necesita una cuenta **sin** acceso de solo lectura.

## Vista general de la pantalla

La pantalla **Dependencias de Módulos** tiene dos partes:

1. El formulario **Nueva dependencia**.
2. La tabla de dependencias registradas:

| Columna | Contenido |
|---|---|
| **Módulo** | Nombre y código del módulo que depende. |
| **Requiere** | Nombre y código del módulo que debe estar activo. |
| **Obligatorio** | **Sí** o **No**. |
| **Creado** | Fecha de registro. |
| (sin título) | Botón **Eliminar**. |

## Agregar una dependencia

1. En **Módulo (el que depende)**, elija el módulo que necesita a otro.
2. En **Requiere que esté activo**, elija el módulo requerido.
3. Deje marcada la casilla **Obligatorio** si el primer módulo no debe poder usarse sin el segundo (viene marcada por defecto).
4. Pulse **Agregar**. La nueva dependencia aparece al inicio de la tabla.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Módulo (el que depende)** | Sí | Módulo que necesita a otro. |
| **Requiere que esté activo** | Sí | Módulo que debe estar activo. No puede ser el mismo módulo. |
| **Obligatorio** | — | Casilla. Marcada por defecto. |

### Qué efecto tiene una dependencia obligatoria

- Al editar los módulos de un hospital, marcar el módulo dependiente marca también automáticamente el módulo requerido, y desmarcar el requerido desmarca en cascada los dependientes. Vea [Hospitales](hospitales.md#pasos-modulos-app-y-modulos-sigarh).
- El sistema no guarda la lista de módulos de un hospital si falta un módulo requerido ("Faltan módulos requeridos: ...").
- En el [Catálogo de módulos](catalogo-modulos.md) no se puede desactivar un módulo del que otro módulo activo depende obligatoriamente.

Las dependencias **no obligatorias** quedan registradas pero no producen estos bloqueos ni marcados automáticos.

## Eliminar una dependencia

1. En la fila de la dependencia, pulse **Eliminar**.
2. En la ventana **¿Eliminar dependencia?** se indica qué módulo dejará de requerir a cuál.
3. Pulse **Eliminar** para confirmar o **Cancelar** para volver.

## Validaciones y mensajes frecuentes

- "Selecciona ambos módulos." — elija un módulo en cada lista.
- "Un módulo no puede depender de sí mismo." — elija dos módulos distintos.
- "Esa dependencia ya existe" — la combinación ya está registrada.
- "Esa dependencia crearía un ciclo entre módulos" — el módulo requerido ya depende (directa o indirectamente) del primero. No se permiten dependencias circulares.
- "No se pudo crear la dependencia" / "No se pudo eliminar" — inténtelo de nuevo.
