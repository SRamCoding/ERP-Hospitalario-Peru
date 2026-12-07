# Mensajito

**Mensajito** es una mensajería interna sencilla para enviar mensajes cortos a otro usuario del hospital o a todos los usuarios de un mismo rol, por ejemplo para avisar que un paciente ya llegó.

**Ruta de menú:** Portal Hospital › Admisión › Mensajito
**Permiso necesario:** módulo *Admisión* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Mensajito**. En la cabecera está el botón **Nuevo mensaje**. Debajo hay dos pestañas:

- **Bandeja de entrada:** mensajes dirigidos a usted o a su rol. Los mensajes **no leídos** se destacan con un borde de color y tienen el botón **Marcar leído**.
- **Enviados:** mensajes que usted envió.

Cada mensaje muestra:

- En **Bandeja de entrada**, el nombre de quien lo envió. En **Enviados**, el destinatario (*Para: usuario* o *Para: rol …*).
- La fecha y hora.
- El texto del mensaje.
- El nombre del paciente relacionado, si el mensaje tiene uno.

Cada pestaña muestra hasta los 200 mensajes más recientes. Si no hay mensajes, verá *Sin mensajes.*

## Enviar un mensaje

1. Pulse **Nuevo mensaje**. Se abre la ventana **Nuevo mensaje**.
2. En **Destinatario**, elija:
    - en el grupo **Por persona**, un usuario concreto (se muestra su nombre y su rol); o
    - en el grupo **Por rol (a todos)**, un rol (**Rol: …**). El mensaje llegará a todos los usuarios con ese rol.
3. Escriba el **Mensaje**.
4. Pulse **Enviar**. El botón se habilita cuando hay destinatario y texto.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Destinatario** | Sí | Un usuario activo del Portal Hospital, o un rol completo. |
| **Mensaje** | Sí | Hasta 500 caracteres. |

## Leer un mensaje

1. Abra la pestaña **Bandeja de entrada**.
2. Lea el mensaje.
3. Pulse **Marcar leído**. El mensaje deja de estar destacado.

!!! note "Nota"
    Un mensaje enviado a un rol aparece en la bandeja de todos los usuarios de ese rol. Si uno de ellos lo marca como leído, queda marcado como leído para todos.

## Validaciones y mensajes frecuentes

- "Destinatario no encontrado" — El usuario elegido ya no está disponible. Elija otro.
- "Este mensaje no está dirigido a ti" — Solo el destinatario (o un usuario de su rol) puede marcarlo como leído.
- "Mensaje no encontrado" — El mensaje ya no existe. Recargue la página.
