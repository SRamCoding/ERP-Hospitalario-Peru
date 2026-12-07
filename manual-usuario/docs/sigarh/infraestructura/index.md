# Infraestructura

El grupo **Infraestructura** reúne dos configuraciones básicas del hospital: las listas de opciones que usan los formularios del sistema (**Catalogos**) y los ambientes de consulta externa (**Consultorios**).

**Ruta de menú:** SIGARH › Infraestructura
**Permiso necesario:** módulo *Infraestructura* habilitado en su perfil. Cada submódulo puede concederse por separado; en el menú solo verá los que tenga habilitados.

## Quién lo usa

- Personal administrativo o de planeamiento que configura el hospital antes de empezar a atender.
- El administrador de SIGARH cuando hay que agregar una nueva opción a una lista o un nuevo consultorio.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Catalogos](catalogos.md) | Registrar los valores de las listas desplegables del sistema (por ejemplo, tipos de cama o tipos de producto). |
| [Consultorios](consultorios.md) | Registrar los consultorios, su piso, su especialidad fija y su capacidad física. |

## Qué depende de esta configuración

| Configuración | Dónde se usa |
|---|---|
| Catálogo **Tipos Cama** | Al crear camas o generarlas desde una sala en [Infraestructura Hospitalaria](../infraestructura-hospitalaria/index.md). |
| Catálogo **Tipos Producto** | Campo **Tipo de producto** de [Medicamentos e Insumos](../config-farmacia/medicamentos-e-insumos.md) y el catálogo de bienes e insumos de Fact - Config en el Portal Hospital. |
| Catálogo **Tipos Grupo Ocupacional** | Formulario de Grupos Ocupacionales en SIGARH › Mantenimiento. |
| **Consultorios** | Portal Hospital › Admisión › [Programacion Medica](../../hospital/admision/programacion-medica.md), donde se asigna médico y turno a cada consultorio. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A["Pisos<br/>(Infraestructura Hospitalaria)"] --> B["Consultorios"]
    C["Especialidades<br/>(Recursos Humanos)"] --> B
    B --> D["Programación Médica<br/>(Portal Hospital)"]
    E["Catalogos"] --> F["Formularios que usan<br/>esas listas"]
```

1. Registre primero los pisos en [Pisos](../infraestructura-hospitalaria/pisos.md) y las especialidades en Recursos Humanos › Especialidades.
2. Cree los consultorios en [Consultorios](consultorios.md), indicando piso y, si corresponde, especialidad fija.
3. Agregue en [Catalogos](catalogos.md) las opciones que necesiten los formularios (por ejemplo, los tipos de cama antes de crear camas).
4. En el Portal Hospital, Admisión ya puede programar a los médicos en esos consultorios.
