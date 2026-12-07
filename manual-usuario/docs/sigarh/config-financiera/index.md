# Config. Financiera

El grupo **Config. Financiera** define los datos que usa el área de cobranza del hospital: los **Seguros** o financiadores, las **Cajas** físicas de cobro y el **Tarifario** de precios.

**Ruta de menú:** SIGARH › Config. Financiera
**Permiso necesario:** módulo *Config. Financiera* habilitado en su perfil. Seguros, Cajas y Tarifario pueden concederse por separado.

## Quién lo usa

- Jefatura de economía, facturación o caja.
- Personal administrativo responsable de convenios y seguros.

## Submódulos

| Submódulo | Para qué sirve |
|---|---|
| [Seguros](seguros.md) | Registrar los seguros y financiadores (SIS, EsSalud, SOAT, particular, etc.). |
| [Cajas](cajas.md) | Registrar las cajas físicas de cobro y su cajero responsable. |
| [Tarifario](tarifario.md) | Definir el precio de cada servicio según especialidad y seguro. |

## Qué depende de esta configuración

| Configuración | Dónde se usa en el Portal Hospital |
|---|---|
| **Seguros** activos | Sugerencias del campo de fuente de financiamiento en Admisión › [Agendamiento](../../hospital/admision/agendamiento.md) y en [Admisión de emergencia](../../hospital/emergencia/admision-de-emergencia.md); selección de seguro en Caja y Farmacia. |
| Seguros que **requieren FUA** | SIS › Formato FUA: lista las atenciones firmadas cuyo financiador exige FUA y permite generarlo. |
| **Cajas** activas | Caja › Mi Caja: el cajero elige una de estas cajas para abrir su turno. |
| **Tarifario** | Caja: el precio que se cobra por consulta externa y emergencia. También alimenta el Catálogo de Servicios de Fact - Config. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    S["Seguros"] --> T["Tarifario"]
    E["Especialidades<br/>(Recursos Humanos)"] --> T
    T --> C["Caja cobra<br/>(Portal Hospital)"]
    K["Cajas"] --> M["Mi Caja<br/>(abrir turno)"]
    M --> C
```

1. Revise que existan los [Seguros](seguros.md) con los que trabaja el hospital.
2. Registre las [Cajas](cajas.md) físicas.
3. Cargue el [Tarifario](tarifario.md): una tarifa por servicio y por cada pagador (SIS, EsSalud, particular, etc.).
4. En el Portal Hospital, el cajero abre su turno en Mi Caja y cobra con los precios del tarifario.
