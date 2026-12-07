# Examenes de Imagenologia

Catálogo de los estudios de imagen que ofrece el hospital (radiografías, ecografías, tomografías, etc.), con su modalidad, región anatómica, duración y precio.

**Ruta de menú:** SIGARH › Imagenologia › Examenes de Imagenologia
**Permiso necesario:** módulo *Imagenologia* de SIGARH, submódulo *Exámenes de Imagenología*, habilitado en su perfil.

## Quién lo usa

- Jefatura o coordinación del servicio de diagnóstico por imágenes, que mantiene el catálogo y sus precios.

## Qué depende de esta configuración

Solo los exámenes marcados como **Activo** se ofrecen en el Portal Hospital:

| Dónde | Uso |
|---|---|
| Portal Hospital › Consulta Externa (atención médica) | El médico solicita estudios de este catálogo en sus [órdenes clínicas](../../hospital/consulta-externa/ordenes-clinicas.md). |
| Portal Hospital › [Imagenes](../../hospital/imagenes/index.md) | Los movimientos y órdenes de imágenes usan los exámenes de este catálogo. El precio de cada examen se toma de este catálogo, salvo que se indique otro. |

!!! note "Nota"
    El precio de los estudios de imagen **no** viene del [Tarifario](../config-financiera/tarifario.md): viene del campo **Precio (S/.)** de este catálogo.

## Vista general de la pantalla

La pantalla se titula **Exámenes de Imagenología** ("Catálogo de estudios de imagen"). Arriba a la derecha está el botón **Nuevo Examen**.

- Buscador **Buscar examen...**
- Selector de modalidad (**Todas las modalidades** o una de las modalidades ya usadas en el catálogo).

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del estudio. |
| **Código** | Código (o "—"). |
| **Modalidad** | Modalidad del estudio. |
| **Región Anatómica** | Parte del cuerpo (o "—"). |
| **Precio (S/.)** | Precio con dos decimales. |
| **Activo** | Visto verde si está activo; aspa gris si no. |
| (última columna) | Enlace **Editar**. |

La lista carga los exámenes por bloques. Al pie verá "Mostrando N de N exámenes" y el botón **Cargar más** si hay más.

## Registrar un examen

1. Haga clic en **Nuevo Examen**.
2. Complete los datos. Elija siempre una **Modalidad**.
3. Haga clic en **Guardar**. Para salir sin grabar, use **Cancelar**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre del Examen** | Sí | Nombre del estudio. |
| **Código** | No | Código interno. |
| **Modalidad** | Sí | **RADIOGRAFÍA**, **ECOGRAFÍA**, **TOMOGRAFÍA**, **RESONANCIA MAGNÉTICA**, **MAMOGRAFÍA**, **DENSITOMETRÍA**, **FLUOROSCOPÍA** u **OTROS**. |
| **Región Anatómica** | No | Por ejemplo, "Tórax", "Abdomen", "Cráneo". |
| **Duración del Examen (minutos)** | No | Número igual o mayor que 0 (por defecto 30). |
| **Precio (S/.)** | No | Número igual o mayor que 0 (por defecto 0). |
| **Preparación** | No | Indicaciones previas para el paciente. |
| **Requiere contraste** | No | Marque la casilla si el estudio usa contraste. |
| **Activo** | No | Marcada por defecto. |

## Editar un examen

1. Haga clic en **Editar** en la fila del examen.
2. Cambie los datos.
3. Haga clic en **Guardar cambios**.

Para dejar de ofrecer un estudio, desmarque **Activo** y guarde.

## Validaciones y mensajes frecuentes

- "Error al guardar" — Revise que el **Nombre del Examen** y la **Modalidad** estén completos, y que la duración y el precio no sean negativos.
- "No hay exámenes registrados" — No hay exámenes que coincidan con la búsqueda o la modalidad elegida.
