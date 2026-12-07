# Medicamentos e Insumos

Catálogo de los productos que utiliza el hospital: medicamentos, insumos y otros bienes. Aquí se registran sus datos de identificación, sanitarios, de control y de cadena de frío.

**Ruta de menú:** SIGARH › Config. Farmacia › Medicamentos e Insumos
**Permiso necesario:** módulo *Config. Farmacia*, submódulo *Medicamentos e Insumos*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Medicamentos e Insumos** ("Catálogo de productos que utiliza el hospital"). Arriba a la derecha está el botón **Nuevo Producto**.

### Indicadores

| Indicador | Qué muestra |
|---|---|
| **Productos** | Total de productos que cumplen los filtros aplicados. |
| **Controlados** | Productos marcados como controlados. |
| **Fiscalizados DIGEMID** | Productos fiscalizados por DIGEMID. |
| **Cadena de frío** | Productos que requieren cadena de frío. |

### Filtros

- Buscador **Nombre, código, DCI...**
- **Condición: todas** o una condición de venta.
- **Forma: todas** o una forma farmacéutica.
- **Controlado**, **DIGEMID**, **SISMED** y **Cadena frío**: elija **Sí** o **No** para filtrar.
- Botones **Activos** (por defecto), **Inactivos** y **Todos**.

### Tabla

| Columna | Contenido |
|---|---|
| **Código** | Código interno / DIGEMID. |
| **Producto** | Nombre comercial y, debajo, nombre genérico y concentración. |
| **Presentación** | Por ejemplo, "Frasco de 10 mL". |
| **Forma** | Forma farmacéutica. |
| **Cond. venta** | Condición de venta. |
| **Marcas** | **C** controlado · **D** DIGEMID · **S** SISMED · **❄** cadena de frío. Si el producto está desactivado, se añade **Inactivo**. |
| **Mín.** | Stock mínimo de alerta. |
| **Acc.** | **Editar** (lápiz) y **Desactivar** (solo en productos activos). |

La tabla carga 50 productos a la vez. Haga clic en **Cargar más** para ver los siguientes.

## Registrar un producto

El formulario **Nuevo Producto** tiene cuatro pasos. Avance con **Siguiente** y retroceda con **Anterior**; también puede volver a un paso ya completado haciendo clic en su nombre en la barra de pasos.

### Paso 1 — Identificación

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Código interno / DIGEMID** | Sí | Máximo 50 caracteres, único en el hospital. |
| **Nombre comercial** | Sí | Máximo 255 caracteres. |
| **Nombre genérico** | Sí | Máximo 255 caracteres. |
| **DCI (principio activo)** | No | Denominación común internacional. |
| **Presentación** | No | Por ejemplo, "Frasco de 10 mL". |
| **Unidad** | No | Por defecto "unidad". Máximo 20 caracteres. |
| **Concentración** | No | Por ejemplo, "500 mg". |
| **Forma farmacéutica** | No | Tableta, Cápsula, Ampolla, Frasco ampolla, Jarabe, Suspensión, Solución, Crema, Pomada, Gel, Parche, Supositorio, Colirio, Inhalador, Polvo para reconstituir u Otro. |
| **Vía de administración** | No | Oral, Intravenosa, Intramuscular, Subcutánea, Tópica, Oftálmica, Inhalada, Rectal, Sublingual, Nasal u Otro. |
| **Código ATC** | No | Máximo 10 caracteres. |

### Paso 2 — Registro y procedencia

| Campo | Obligatorio | Descripción |
|---|---|---|
| **N° de registro sanitario** | No | Registro sanitario del producto. |
| **Laboratorio / Fabricante** | No | |
| **País de origen** | No | |
| **Condición de venta** | Sí | **Sin receta** (por defecto), **Con receta médica simple**, **Con receta retenida en farmacia** o **Bajo estricto control médico**. Si exige receta, el marcador **Requiere receta** se enciende automáticamente. |

### Paso 3 — Clasificación, precios y control

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo de producto** | No | Opciones del catálogo **Tipos Producto**. Si no hay, aparece el aviso para crearlas en [Catalogos](../infraestructura/catalogos.md). |
| **Precio de referencia** | No | En soles. No es el precio de venta de cada lote. |
| **Stock mínimo de alerta** | Sí | Número igual o mayor que 1 (por defecto 10). |
| **Requiere receta** | No | Se ajusta solo según la condición de venta; puede cambiarlo manualmente. |
| **Controlado** | No | Marca de producto controlado. |
| **Fiscalizado DIGEMID** | No | Marca de producto fiscalizado. |
| **Reportar SISMED** | No | Al encenderlo aparece el campo **Precio de referencia SISMED**. |
| **Estado** (**Producto Activo**) | No | Encendido por defecto. |

### Paso 4 — Cadena de frío

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Requiere cadena de frío** | No | Al encenderlo aparecen los campos de temperatura. |
| **Temperatura mínima (°C)** | No | Por ejemplo, 2. |
| **Temperatura máxima (°C)** | No | Por ejemplo, 8. No puede ser menor que la mínima. |

Al terminar el paso 4, haga clic en **Crear**, o en **Crear y otro** para empezar un producto nuevo con el formulario vacío.

En la columna derecha verá un **Resumen** con el código, el producto, la condición, el precio de referencia y el stock mínimo.

## Editar un producto

1. Haga clic en el icono del lápiz (**Editar**).
2. Recorra los pasos y cambie los datos necesarios.
3. En el último paso haga clic en **Guardar Cambios**.

Si cambia la **Condición de venta**, el marcador **Requiere receta** se ajusta automáticamente.

## Desactivar un producto

1. Haga clic en el botón **Desactivar** de la fila.
2. Confirme el mensaje "Desactivar el producto ...?".

El producto no se borra: queda **Inactivo**, conserva su historial y deja de ofrecerse en el Portal Hospital. Para volver a activarlo, edítelo y encienda **Producto Activo**.

!!! warning "Importante"
    No se puede desactivar un producto que todavía tiene existencias con stock mayor que cero.

## Validaciones y mensajes frecuentes

- "El código interno / DIGEMID es requerido" / "El nombre comercial es requerido" / "El nombre genérico es requerido" — Complete el paso 1.
- "El stock mínimo debe ser 1 o mayor" — Corrija el stock mínimo en el paso 3.
- "La temperatura mínima no puede ser mayor que la máxima" — Corrija las temperaturas en el paso 4.
- "Ya existe un producto con el código ..." — Use otro código.
- "No se puede desactivar: el producto tiene existencias con stock mayor que cero" / "No se puede eliminar: el producto tiene existencias con stock mayor que cero" — Primero dé salida a las existencias en Farmacia.
