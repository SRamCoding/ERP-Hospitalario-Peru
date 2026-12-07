# Seguros

Registra los seguros y convenios (financiadores) con los que trabaja el hospital: SIS, EsSalud, SOAT, seguros privados, convenios y atención particular.

**Ruta de menú:** SIGARH › Config. Financiera › Seguros
**Permiso necesario:** módulo *Config. Financiera*, submódulo *Seguros*, habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Seguros** ("Seguros y convenios del hospital"). Arriba a la derecha está el botón **Nuevo Seguro**.

### Indicadores

| Indicador | Qué muestra |
|---|---|
| **Total Seguros** | Seguros registrados. |
| **Activos** | Seguros activos. |
| **Inactivos** | Seguros inactivos. |
| **Tipos Diferentes** | Cantidad de tipos distintos registrados. |

### Filtros

- Buscador **Buscar por nombre, RUC o tipo...**
- Botones **Todos**, **Activos** e **Inactivos**.
- Número de resultados y botón **Limpiar**.

### Tabla

| Columna | Contenido |
|---|---|
| **Nombre** | Nombre del seguro. |
| **RUC** | RUC de la aseguradora (o "-"). |
| **Tipo** | Tipo de seguro (o "-"). |
| **Cobertura** | Porcentaje de cobertura (o "-"). |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | **Editar** (lápiz). Esta pantalla no tiene opción para eliminar seguros. |

## Crear un seguro

1. Haga clic en **Nuevo Seguro**.
2. Complete los datos del formulario **Configuracion del Seguro**.
3. Haga clic en **Crear Seguro**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Nombre del Seguro** | Sí | Por ejemplo, "Seguro Integral de Salud". |
| **RUC** | Sí | 11 dígitos. |
| **Tipo** | Sí | **SIS** (por defecto), **EsSalud**, **SOAT**, **Privado**, **Convenio** o **Particular**. |
| **Cobertura (%)** | Sí | Número entre 0 y 100 (por defecto 100). |
| **Contacto** | No | Persona de contacto. |
| **Telefono** | No | |
| **Direccion** | No | Dirección de la aseguradora. |
| **Seguro Activo** | No | Encendido por defecto. Los seguros inactivos no estarán disponibles en el Portal Hospital. |

!!! warning "Importante"
    En la versión actual, el sistema solo conserva el **Nombre del Seguro** y el estado **Seguro Activo**. Los datos de **RUC**, **Tipo**, **Cobertura (%)**, **Contacto**, **Telefono** y **Direccion** se piden en el formulario pero no quedan guardados; por eso en la tabla esas columnas aparecen con "-".

## Editar un seguro

1. Haga clic en el icono del lápiz (**Editar**).
2. Cambie el nombre o el estado.
3. Haga clic en **Guardar Cambios**.

Para dejar de ofrecer un seguro, apague **Seguro Activo** y guarde.

## Seguros que requieren FUA

Cada seguro tiene internamente una indicación de si **requiere FUA** (Formato Único de Atención), el documento que exige el SIS para el reembolso. Esta indicación **no se muestra ni se puede cambiar** desde esta pantalla.

Los seguros estándar que el sistema puede precargar para cada hospital son:

| Seguro | ¿Requiere FUA? |
|---|---|
| SIS - Seguro Integral de Salud | Sí |
| EsSalud - Seguro Social de Salud | No |
| Sanidad de las Fuerzas Armadas | No |
| Sanidad de la Policía Nacional del Perú | No |
| EPS - Entidad Prestadora de Salud | No |
| SOAT - Seguro Obligatorio de Accidentes de Tránsito | No |
| Particular | No |

Un seguro creado desde esta pantalla queda marcado como que **no** requiere FUA.

!!! info "Normativa"
    El FUA es el formato propio del SIS para el reembolso de las atenciones de sus asegurados.

## Cómo usa el Portal Hospital estos seguros

- En Admisión › [Agendamiento](../../hospital/admision/agendamiento.md) y en [Admisión de emergencia](../../hospital/emergencia/admision-de-emergencia.md), el campo de fuente de financiamiento sugiere los nombres de los seguros activos.
- El sistema reconoce el seguro de una atención **comparando el texto** de la fuente de financiamiento con el **nombre** del seguro (sin importar mayúsculas y minúsculas). Si coinciden:
    - Caja aplica la tarifa diferenciada de ese seguro (vea [Tarifario](tarifario.md)).
    - Si el seguro requiere FUA, la atención firmada aparece como pendiente en SIS › Formato FUA.

!!! tip "Consejo"
    Al registrar citas y admisiones, elija el nombre del seguro desde la lista de sugerencias en lugar de escribirlo a mano. Si el texto no coincide exactamente con el nombre registrado aquí, no se aplicará la tarifa del seguro ni se pedirá FUA.

## Validaciones y mensajes frecuentes

- "El nombre del seguro es requerido" — Complete el nombre.
- "El RUC es requerido" / "El RUC debe tener 11 digitos" — Ingrese un RUC de 11 dígitos.
- "El porcentaje de cobertura es requerido" / "El porcentaje debe estar entre 0 y 100" — Corrija la cobertura.
- "Error al guardar" — Hubo un problema al grabar. Inténtelo de nuevo.
