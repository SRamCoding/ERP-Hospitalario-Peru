# Diagnósticos

Esta pantalla permite buscar en el catálogo de diagnósticos CIE-10 del hospital y ver los datos de cada diagnóstico.

**Ruta de menú:** Portal Hospital › General › Diagnósticos
**Permiso necesario:** módulo *General* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **General · Diagnósticos**. Los elementos comunes se explican en [General](index.md#elementos-comunes-de-las-tres-pantallas).

**Filtros:**

| Filtro | Descripción |
|---|---|
| **Buscar** | Código CIE-10 o parte de la descripción ("Código CIE-10 o descripción..."). |
| **Capítulo** | **Todos** o uno de los capítulos CIE-10 del catálogo. |

La lista está ordenada por código CIE-10.

| Columna | Qué muestra |
|---|---|
| **CIE-10** | Código del diagnóstico. |
| **Descripción** | Nombre del diagnóstico. |
| **Capítulo** | Capítulo CIE-10, o "—". |
| **Sexo** | Sexo al que se aplica el diagnóstico. |

## Buscar un diagnóstico

1. Escriba el código (por ejemplo, "J06") o parte de la descripción en **Buscar**.
2. Si quiere acotar, elija un **Capítulo**.
3. Haga clic en **Buscar**.

## Ver el detalle de un diagnóstico

Haga clic en el icono del ojo (Ver detalle). El panel muestra:

- El código CIE-10 y, si existe, su equivalente CIE-9.
- **Capítulo**, **Grupo** y **Categoría**.
- **Sexo** y, si están definidos, el rango de edad en que se aplica.
- Etiquetas, cuando corresponden: **Morbilidad**, **Intrahospitalario**, **Gestación**.
- La vigencia del diagnóstico ("Vigente desde … hasta …"), si está registrada.

!!! tip "Consejo"
    Use esta pantalla para confirmar el código exacto antes de registrarlo en una atención. Los diagnósticos que se registran en las atenciones son los que luego aparecen en el [Formato HIS](../his/formato-his.md).
