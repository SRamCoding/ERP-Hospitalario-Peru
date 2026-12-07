# Visor Colas

Esta pantalla muestra, en tiempo real, cuántos pacientes, órdenes y recetas están esperando en cada área del hospital.

**Ruta de menú:** Portal Hospital › Informes › Visor Colas
**Permiso necesario:** módulo *Informes* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Visor de Colas**. No tiene filtro de fechas: siempre muestra la situación del momento en que se cargó. Para ver los datos más recientes, haga clic en **Actualizar**.

| Tarjeta | Qué cuenta |
|---|---|
| **Lista de espera (Admisión)** | Pacientes en la lista de espera de Admisión con estado pendiente. |
| **Citas de hoy pendientes** | Citas de Consulta Externa de hoy que siguen separadas (aún no atendidas). |
| **Emergencia: sin triaje** | Pacientes admitidos en Emergencia que todavía no pasaron a atención. La tarjeta se resalta cuando hay al menos uno. |
| **Emergencia: en atención** | Pacientes de Emergencia que están siendo atendidos. |
| **Laboratorio pendiente** | Órdenes de laboratorio en estado pendiente. |
| **Imagenología pendiente** | Órdenes de imágenes en estado pendiente. |
| **Farmacia: recetas pendientes** | Recetas que farmacia aún no ha despachado. |

Al pie se indica la fecha y hora de la última actualización ("Actualizado: …").

!!! note "Nota"
    La pantalla no se actualiza sola. Haga clic en **Actualizar** cada vez que necesite cifras al día.

## Consejos

- Revise primero la tarjeta **Emergencia: sin triaje**: si está resaltada, hay pacientes de emergencia esperando su primera evaluación.
- Para ver el histórico de órdenes y recetas por estado en un periodo, use [Gestion Tickets](gestion-tickets.md).
