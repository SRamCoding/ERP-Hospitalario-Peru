# Servicios

Esta pantalla muestra el catálogo de servicios activos del hospital, con su departamento, piso y tiempo de atención.

**Ruta de menú:** Portal Hospital › General › Servicios
**Permiso necesario:** módulo *General* habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **General · Servicios**. El campo **Buscar** acepta nombre o código ("Nombre o código..."). La lista está ordenada por nombre. Los elementos comunes se explican en [General](index.md#elementos-comunes-de-las-tres-pantallas).

| Columna | Qué muestra |
|---|---|
| **Código** | Código del servicio, o "—". |
| **Nombre** | Nombre del servicio. |
| **Departamento** | Departamento al que pertenece, o "—". |
| **Tiempo atención** | Minutos por atención, o "—" si no está configurado. |

## Ver el detalle de un servicio

1. Busque el servicio y haga clic en el icono del ojo (Ver detalle).
2. El panel muestra:
    - Código, departamento y piso.
    - **Tiempo de atención:** los minutos configurados o, si no hay, "No configurado (usa 15 min por defecto)".
    - La descripción del servicio, si tiene.

!!! note "Nota"
    El tiempo de atención se usa como referencia de la duración de cada atención del servicio. Si no está configurado, el sistema considera 15 minutos.
