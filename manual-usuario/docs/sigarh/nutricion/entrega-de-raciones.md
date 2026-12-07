# Entrega de Raciones

Pantalla para el momento de servir: busca la ración de una persona por su DNI y confirma la entrega.

**Ruta de menú:** SIGARH › Nutricion › Entrega de Raciones
**Permiso necesario:** módulo *Nutricion*, submódulo *Entrega de Raciones*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Entrega de Raciones** ("Busca al personal por DNI para registrar la entrega"). Tiene dos campos:

- **DNI del Personal**, con el botón **Buscar**.
- **Fecha**, que por defecto es hoy.

Al encontrar una ración se muestra una ficha con **Nombre**, **Dependencia**, **Tipo Ración** y **Estado**.

## Entregar una ración

1. Revise la **Fecha**.
2. Escriba el DNI en **DNI del Personal** (8 dígitos).
3. Pulse la tecla Enter o haga clic en **Buscar**.
4. Revise los datos de la ficha.
5. Si el estado es **Pendiente**, haga clic en **Confirmar Entrega**.
6. Verá el mensaje "✓ Ración entregada correctamente" y el estado cambia a **✓ Entregado**.

!!! note "Si la persona tiene varias raciones el mismo día"
    La búsqueda muestra primero la ración pendiente más antigua de esa persona en la fecha. Después de entregarla, vuelva a buscar el mismo DNI para ver la siguiente ración pendiente. Cuando ya no quedan pendientes, se muestra la última ración entregada.

!!! tip "Consejo"
    El botón **Buscar** no hace nada si el DNI tiene menos de 8 dígitos.

## Validaciones y mensajes frecuentes

- "No se encontró ración para este DNI en la fecha seleccionada" — No hay ración registrada para esa persona ese día. Revise el DNI y la fecha, o regístrela en [Registro de Raciones](registro-de-raciones.md).
- "La ración ya fue entregada" — La ración ya se había entregado.
- "Su perfil no permite buscar raciones" — Su perfil no tiene ni *Registro de Raciones* ni *Entrega de Raciones*.
- "Error al buscar la ración" / "Error al registrar la entrega" — Inténtelo de nuevo.
