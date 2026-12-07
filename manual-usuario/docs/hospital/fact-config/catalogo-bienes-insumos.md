# Catalogo de Bienes e Insumos

Permite consultar los medicamentos, insumos y demás productos activos del hospital, con su precio referencial y sus datos sanitarios. Es solo de consulta.

**Ruta de menú:** Portal Hospital › Fact - Config › Catalogo de Bienes e Insumos
**Permiso necesario:** módulo *Fact - Config* habilitado en su perfil.

## Vista general de la pantalla

- Botón **Actualizar** en la cabecera: vuelve a cargar la lista.
- Aviso "Catálogo administrado en SIGARH · Config. Farmacia. Solo consulta desde aquí."
- Filtros:
    - **Buscar**: nombre, código o DCI.
    - **Tipo de producto**: **Todos** o un tipo específico.
- Botón **Buscar**.
- Tabla con el total de registros (**… registros**), 20 por página, ordenada por nombre comercial:

| Columna | Contenido |
|---|---|
| **Código** | Código interno del producto. |
| **Nombre comercial** | Nombre comercial. |
| **DCI** | Denominación común internacional. |
| **Tipo** | Tipo de producto. |
| **Precio ref. S/** | Precio referencial. |
| (sin título) | Icono del ojo (Ver detalle). |

Use **Anterior** y **Siguiente** para cambiar de página.

## Buscar un producto

1. Escriba en **Buscar** el nombre comercial, nombre genérico, código o DCI. Si escribe varias palabras, el producto debe coincidir con todas.
2. Si lo desea, elija un **Tipo de producto**.
3. Haga clic en **Buscar**.

## Ver el detalle de un producto

1. Haga clic en el icono del ojo.
2. Debajo de la tabla aparece la ficha del producto con:
    - **Código**, **Tipo** y **Unidad**.
    - **DCI**, **Genérico**, **Presentación** y concentración.
    - **Precio referencial S/** y, si existe, el precio **SISMED S/**.
    - **Registro sanitario** y **Condición de venta**.
    - Etiquetas, cuando corresponden: **Requiere receta**, **Controlado**, **Fiscalizado DIGEMID**, **Reporta a SISMED**.
3. Haga clic en **Cerrar** para ocultar la ficha.

## Validaciones y mensajes frecuentes

- "Sin resultados." — Ningún producto activo coincide con la búsqueda.
- "Bien o insumo no encontrado en este hospital" — El producto ya no está disponible. Haga clic en **Actualizar**.

!!! note "Nota"
    Solo se muestran productos activos. Si falta un producto o un precio está desactualizado, solicite el cambio al responsable de SIGARH › Config. Farmacia.
