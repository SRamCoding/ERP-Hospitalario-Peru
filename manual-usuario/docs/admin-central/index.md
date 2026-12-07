# Admin Central

El portal **Admin Central** es el panel desde el que se administra toda la red de hospitales del ERP Hospitalario. Desde aquí se registran los hospitales, se define qué módulos puede usar cada uno, se gestionan las cuentas administradoras y se consultan reportes y auditorías de toda la plataforma.

**Ruta de acceso:** `/admin`
**Permiso necesario:** cuenta del panel Admin Central con rol **Administrativo**.

## Quién lo usa

- **Administradores de la plataforma**: crean y configuran hospitales, niveles, módulos y cuentas.
- **Cuentas de solo lectura (Auditor)**: pueden consultar y exportar todo el panel, pero no pueden crear, editar, desactivar ni eliminar nada. Si una cuenta de este tipo intenta un cambio, el sistema responde: "Tu cuenta tiene acceso de solo lectura -- no puedes realizar esta acción".

## Menú del portal

| Grupo | Opción | Página del manual |
|---|---|---|
| — | **Escritorio** | [Escritorio](escritorio.md) |
| **Administración global** | **Hospitales** | [Hospitales](hospitales.md) |
| | **Administradores** | [Administradores](administradores.md) |
| | **Usuarios por hospital** | [Usuarios por hospital](usuarios-por-hospital.md) |
| **Administración de módulos** | **Catálogo de módulos** | [Catálogo de módulos](catalogo-modulos.md) |
| | **Dependencias entre módulos** | [Dependencias entre módulos](dependencias-modulos.md) |
| | **Niveles hospitalarios** | [Niveles hospitalarios](niveles-hospitalarios.md) |
| **Reportes del sistema** | **Reportes mensuales**, **Hospitales y Módulos**, **Exportar Datos** | [Reportes del sistema](reportes.md) |
| **Auditorías** | **Auditoria del ERP**, **Auditoria por Hospital** | [Auditorías](auditoria.md) |

Además, desde el icono del engranaje (Configuración) se accede a **Mi Perfil**: vea [Mi Perfil](mi-perfil.md).

## Elementos comunes de la pantalla

### Menú lateral

- Muestra el título **Admin Central** y, al pie, el nombre y correo de la cuenta con la que inició sesión.
- En computadora, el botón con flecha doble (Contraer menú lateral) reduce el menú a solo iconos; vuelva a pulsarlo para expandirlo.
- En celular, el menú se abre con el botón de tres líneas (Abrir menú) y se cierra con la **X** o tocando fuera de él.
- **Cerrar sesion** (al pie del menú) cierra la sesión **en todos los dispositivos** donde haya iniciado sesión, no solo en el actual.

### Buscador superior

El cuadro **Buscar hospitales, cuentas admin...** busca a medida que escribe (a partir de 2 caracteres).

1. Escriba parte del nombre o dominio de un hospital, o el nombre o correo de una cuenta.
2. Los resultados aparecen agrupados en **Hospitales** y **Cuentas admin**.
3. Haga clic en un resultado para abrirlo, o pulse **Enter** para ir directamente al primero.
4. Pulse **Esc** para cerrar el panel de resultados.

Si no hay coincidencias verá "Sin resultados para ..."; si la búsqueda falla, "No se pudo buscar. Intenta de nuevo."

### Notificaciones (campana)

El icono de la campana muestra un número rojo con las notificaciones sin leer (se actualiza sola periódicamente).

1. Haga clic en la campana para ver la lista **Notificaciones**.
2. Haga clic en una notificación para marcarla como leída y, si tiene un enlace, ir a la pantalla relacionada (por ejemplo, el hospital que se acaba de crear).
3. Use **Marcar todas leídas** para limpiar el contador.
4. Si hay más notificaciones antiguas, pulse **Cargar más** al final de la lista.

El sistema genera notificaciones, entre otras, cuando un hospital termina de crearse ("Hospital creado: ..."), cuando su aprovisionamiento falla ("Error al aprovisionar: ...") o queda atascado ("Aprovisionamiento atascado: ..."), cuando se activa o desactiva un hospital, cuando se actualizan sus módulos y cuando se crea una cuenta admin.

### Menú de configuración (engranaje)

- **Mi Perfil**: datos de su propia cuenta.
- **Cerrar Sesión**: igual que la opción del menú lateral.

## Flujo típico de trabajo

Para poner en marcha un hospital nuevo, el orden recomendado es:

```mermaid
flowchart LR
    A[Revisar catálogo y dependencias de módulos] --> B[Crear o revisar el nivel hospitalario]
    B --> C[Crear el hospital]
    C --> D[Esperar el aprovisionamiento]
    D --> E[Ajustar módulos del hospital]
    E --> F[Crear cuentas adicionales]
```

1. **Revise el catálogo de módulos** y sus dependencias: solo los módulos activos pueden asignarse a un hospital. Vea [Catálogo de módulos](catalogo-modulos.md) y [Dependencias entre módulos](dependencias-modulos.md).
2. **Cree o revise el nivel hospitalario** (por ejemplo, un nivel MINSA). Cada nivel trae una lista de módulos por defecto. Vea [Niveles hospitalarios](niveles-hospitalarios.md).
3. **Cree el hospital** con el asistente de 4 pasos: elija el nivel, complete la identidad, registre las dos cuentas iniciales (Administrador del Hospital y Usuario SIGARH) y confirme los módulos. Vea [Hospitales](hospitales.md#registrar-un-hospital-nuevo).
4. **Espere el aprovisionamiento**: el hospital aparece como **Aprovisionando...** mientras se prepara. Al terminar pasa a **Activo**; si falla, a **Error al aprovisionar** y podrá reintentarlo.
5. **Ajuste los módulos** del hospital si hace falta, desde su pantalla de edición.
6. **Cree cuentas adicionales**: administradores del propio portal en [Administradores](administradores.md) o cuentas del panel hospitalario en [Usuarios por hospital](usuarios-por-hospital.md). Las cuentas SIGARH se crean desde SIGARH › Mantenimiento › Usuarios del hospital.

!!! note "Nota"
    La cuenta administradora del hospital y la cuenta SIGARH iniciales se crean automáticamente durante el aprovisionamiento con los datos que usted ingresa en el asistente. No es necesario crearlas por separado.
