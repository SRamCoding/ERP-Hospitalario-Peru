# Reprogramaciones Bloque

Mueve varias sesiones programadas a otra programación de una sola vez (por ejemplo, cuando un tecnólogo no podrá atender su turno). En pantalla se muestra con el título **Reprogramaciones en Bloque**.

**Ruta de menú:** Portal Hospital › Medicina Fisica › Reprogramaciones Bloque
**Permiso necesario:** módulo *Medicina Fisica* habilitado en su perfil.

## Vista general de la pantalla

- Formulario **Reprogramar sesiones en bloque**.
- Después de reprogramar: tabla **Sesiones reprogramadas** con **Paciente**, **Nueva programación** y **Nueva hora**.

## Reprogramar sesiones

1. Complete los campos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **IDs de sesión a mover (separados por coma)** | Sí | Identificadores internos de las sesiones, separados por comas. |
| **ID de la programación destino** | Sí | Identificador interno de la programación a la que se moverán. |
| **Mensaje (opcional)** | No | Nota que se agrega a la evolución de cada sesión movida, precedida de "[Reprogramado]". Hasta 500 caracteres. |

2. Haga clic en **Reprogramar**. Verá "N sesión(es) reprogramada(s)." y la tabla de resultados.

El sistema coloca las sesiones, en orden, en los primeros cupos libres de la programación destino y recalcula su hora de fin.

!!! warning "Importante"
    La operación es de todo o nada: si una sola sesión no puede moverse, no se mueve ninguna.

## Condiciones

- La programación destino debe estar **activa** (no bloqueada).
- Debe tener **cupos libres suficientes** para todas las sesiones indicadas.
- Todas las sesiones deben estar en estado **programada**.

## Validaciones y mensajes frecuentes

- "La programación destino no está activa".
- "La programación destino no tiene cupos suficientes para reprogramar todas las sesiones".
- "Alguna de las sesiones indicadas no existe".
- "La sesión … no está en estado 'programada'".
- "Programación destino no encontrada".
