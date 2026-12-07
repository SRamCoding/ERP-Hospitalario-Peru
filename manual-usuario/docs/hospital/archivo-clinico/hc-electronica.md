# HC Electronica

Esta pantalla muestra solo las historias clínicas que ya fueron digitalizadas, para consultar sus hojas escaneadas y el texto reconocido sin tener que pedir la historia física.

**Ruta de menú:** Portal Hospital › Archivo Clinico › HC Electronica
**Permiso necesario:** módulo *Archivo Clínico* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **HC Electrónica**, con el subtítulo "Historias clínicas ya digitalizadas y disponibles en electrónico."

Es la misma pantalla de [Historias Clinicas](historias-clinicas.md), con dos diferencias:

- La lista muestra únicamente historias en estado **Digitalizada**.
- No aparece el filtro **Digitalización**; solo **Paciente, documento o N.° de HC** y **Ubicación actual**.

Las acciones de cada fila (**Ficha PDF**, **HC completa**, **Ver**, **Digitalización** y **Desmarcar**) funcionan igual que en [Historias Clinicas](historias-clinicas.md).

!!! note "Nota"
    Si hace clic en **Desmarcar**, la historia deja de estar digitalizada y desaparece de esta lista. La encontrará en [Historias Clinicas](historias-clinicas.md) con el filtro **Sin digitalizar**.

## Consultar los documentos digitalizados

1. Busque la historia y haga clic en **Digitalización** en su fila.
2. Se abre un panel lateral. A la izquierda verá la lista de documentos, cada uno con su tipo, la fecha del documento y, si corresponde, el número de página (por ejemplo, "pág. 2"). Están ordenados del más reciente al más antiguo.
3. Haga clic en un documento para abrirlo. Se muestra:
    - El tipo de documento, la fecha y el **Origen** (el sistema de digitalización y la referencia del documento).
    - La imagen de la hoja escaneada. Haga clic sobre la imagen para ampliarla y otra vez para reducirla. Si el documento no tiene imagen, aparece "Sin imagen".
    - El **Texto reconocido (OCR)**, es decir, el texto que el sistema de escaneo leyó de la hoja. Con el botón **Copiar** puede copiarlo al portapapeles.
    - Al pie, quién importó el documento, la fecha y hora de importación y un código de verificación (SHA-256) que permite comprobar que el documento no fue alterado.
4. Para salir, haga clic en **Cerrar**, haga clic fuera del panel o pulse la tecla Esc.

## Buscar un texto dentro de los documentos

1. Con el panel de **Digitalización** abierto, escriba la palabra o frase en "Buscar en el texto de los documentos…".
2. Pulse Enter o haga clic en **Buscar**.
3. La lista muestra solo los documentos cuyo texto o tipo contiene todas las palabras escritas. En el texto reconocido, las palabras buscadas aparecen resaltadas.

Si ningún documento contiene lo buscado, aparece "Ningún documento contiene ese texto." Borre el texto y haga clic en **Buscar** para volver a ver todos los documentos.

## Importar la digitalización

La importación trae, desde el sistema de digitalización del hospital, las hojas escaneadas de la historia física (imagen y texto reconocido). El sistema las busca usando el DNI del paciente, su número de HC actual y sus números de HC anteriores.

1. Abra el panel con el botón **Digitalización** de la historia (desde esta pantalla o desde [Historias Clinicas](historias-clinicas.md)).
2. Haga clic en **Importar digitalización**. Mientras trabaja, el botón dice **Importando…**.
3. Al terminar, el sistema muestra un resumen, por ejemplo: "3 importado(s), 1 ya existían". Si algún documento fue rechazado, se indica su referencia y el motivo.
4. Si se importó al menos un documento, la historia queda marcada como **Digitalizada** automáticamente.

!!! tip "Consejo"
    Puede volver a importar cuantas veces quiera: los documentos que ya estaban importados no se duplican, solo se cuentan como "ya existían".

Si la historia todavía no tiene documentos, el panel muestra "Esta HC aún no tiene documentos digitalizados. Use «Importar digitalización»."

## Validaciones y mensajes frecuentes

- "El sistema de digitalización no tiene documentos para este paciente (DNI/HC …)" — Todavía no se escanearon hojas de esta historia, o se escanearon con otro número. Coordine con el área de digitalización.
- "El identificador no corresponde a esta HC" — Aparece como motivo de rechazo cuando un documento recibido pertenece a otro paciente. Ese documento no se importa.
- Motivo de rechazo relacionado con la imagen escaneada (por ejemplo, que supera 5 MB) — La imagen de ese documento no es válida o es demasiado grande. El documento no se importa; pida que se vuelva a escanear.
- "El conector de digitalización configurado no está disponible" — El enlace con el sistema de digitalización no está funcionando. Informe al administrador del sistema.
- "No se pudo importar desde el sistema de digitalización." — Error general al importar. Vuelva a intentarlo más tarde.
- "No se pudieron cargar los documentos." / "No se pudo abrir el documento." — Vuelva a abrir el panel o haga clic en **Actualizar**.
- "El navegador no permitió copiar el texto." — Su navegador bloqueó el portapapeles. Seleccione el texto con el mouse y cópielo manualmente.
