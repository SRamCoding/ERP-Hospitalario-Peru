# Firma Electronica

El módulo **Firma Electronica** centraliza la firma de los documentos clínicos y deja un registro de trazabilidad de quién firmó qué y cuándo. Reúne en una sola bandeja las atenciones de **Consulta Externa** y de **Emergencia** que el médico tiene pendientes de cerrar.

**Ruta de menú:** Portal Hospital › Firma Electronica
**Permiso necesario:** módulo *Firma Electronica* habilitado en su perfil.

## Quién lo usa

| Perfil | Qué hace |
|---|---|
| Médico | Ve sus atenciones pendientes de firma y las firma. |
| Jefaturas, auditoría, calidad | Consultan la pestaña **Trazabilidad** con todas las firmas registradas en el hospital. |

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Bandeja](bandeja.md) | Firmar atenciones pendientes y consultar la trazabilidad de firmas. |

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Citas por Confirmar] --> B[Registro de Triaje]
    B --> C[Atención médica<br/>registrada - Borrador]
    C --> D[Órdenes generadas]
    D --> E[Firma: Cerrar atención<br/>o Bandeja de Firma]
    E --> F[Trazabilidad<br/>y Ficha PDF]
```

1. La cita se confirma en [Citas por Confirmar](../consulta-externa/citas-por-confirmar.md) y se registra el triaje en [Registro de Triaje](../consulta-externa/registro-de-triaje.md).
2. El médico registra la [Atención médica](../consulta-externa/atencion-medica.md) y genera las [Órdenes clínicas](../consulta-externa/ordenes-clinicas.md). Mientras no se cierre, la atención está en borrador y aparece en la [Bandeja](bandeja.md).
3. El médico firma la atención. Lo habitual es hacerlo con **Cerrar atención** dentro de la propia atención, ingresando su PIN.
4. Cada firma queda con el nombre del médico, su colegiatura, la fecha y hora y un código de verificación (SHA-256).

## Quién puede firmar

La firma solo se aplica si el usuario:

- Tiene una cuenta médica del Portal Hospital vinculada a su ficha de empleado.
- Es el médico responsable de la atención (en Consulta Externa, el médico programado para la cita).
- Tiene profesión de médico, colegiatura habilitada y número de CMP o colegiatura registrado.
- Tiene configurado su PIN de firma en **Mi Perfil** (ver [Configurar el PIN de firma](../consulta-externa/atencion-medica.md#configurar-el-pin-de-firma)).

!!! info "Normativa"
    La pantalla cita la **Ley N.° 30024** (RENHICE) y la **Ley N.° 27269** (Firmas y Certificados Digitales). La firma que aplica el sistema es una **firma electrónica interna del establecimiento**: no utiliza un certificado digital.
