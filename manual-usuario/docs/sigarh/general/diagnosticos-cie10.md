# Diagnosticos CIE-10

Consulta del catálogo oficial de diagnósticos CIE-10 del MINSA cargado en el sistema. Es la misma lista que usan los médicos y el personal de estadística al registrar diagnósticos en el Portal Hospital.

**Ruta de menú:** SIGARH › General › Diagnosticos CIE-10
**Permiso necesario:** módulo *General*, submódulo *Diagnósticos CIE-10*, habilitado en su perfil.

!!! info "Normativa"
    El catálogo corresponde a la Clasificación Internacional de Enfermedades (CIE-10) en la versión oficial publicada por el MINSA.

!!! note "Solo consulta"
    Esta pantalla permite buscar y ver el detalle de los diagnósticos. No tiene botones para crear, editar ni eliminar códigos.

## Vista general de la pantalla

La pantalla se titula **Diagnósticos CIE-10**. Debajo del título se indica "Catálogo oficial MINSA · N códigos", con el total de códigos encontrados.

- Buscador **Código, diagnóstico o categoría...**, con el botón **Limpiar** cuando hay texto.
- Selector **Filas** para ver 25, 50 o 100 diagnósticos por página.

| Columna | Contenido |
|---|---|
| **Código** | Código CIE-10. |
| **Diagnóstico** | Descripción oficial. |
| **Categoría** | Categoría (o "—"). |
| **Estado** | **Vigente** o **Inactivo**. |
| **Detalle** | Enlace **Ver**. |

Al pie verá "Mostrando N–N de N" y los botones de página (anterior, números de página y siguiente).

## Buscar un diagnóstico

1. Escriba en el buscador parte del código (por ejemplo, "J18"), de la descripción o de la categoría.
2. La lista se actualiza sola un momento después de dejar de escribir y vuelve a la página 1.
3. Para ver todo el catálogo otra vez, haga clic en **Limpiar**.

## Ver el detalle de un diagnóstico

Haga clic en **Ver** en la fila del diagnóstico. Se abre la pantalla **Detalle del diagnóstico CIE-10** ("Información oficial del catálogo MINSA") con:

| Dato | Descripción |
|---|---|
| Código y descripción | En la cabecera, junto al estado **Vigente** o **Inactivo**. |
| **Capítulo** | Capítulo de la CIE-10 (o "No especificado"). |
| **Grupo** | Grupo (o "No especificado"). |
| **Categoría** | Categoría (o "No especificada"). |
| **Código CIE-9 relacionado** | Si existe. |
| **Aplicación por sexo** | A qué sexo aplica el diagnóstico. |
| **Edad mínima** / **Edad máxima** | Rango de edad, o "Sin restricción". |

Para regresar, haga clic en **Volver al catálogo**.

## Validaciones y mensajes frecuentes

- "No se encontraron diagnósticos" — Ningún código coincide con lo escrito. Pruebe con menos letras o con el código.
- "No se pudo cargar el catálogo CIE-10" / "No se pudo cargar el diagnóstico" — Haga clic en **Reintentar**.
