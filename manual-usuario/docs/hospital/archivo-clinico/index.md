# Archivo Clinico

El módulo **Archivo Clínico** sirve para controlar las historias clínicas (HC) físicas del hospital: saber dónde está cada una, registrar sus traslados, marcar cuáles ya fueron digitalizadas, consultar las hojas escaneadas y descargar la historia en PDF.

**Ruta de menú:** Portal Hospital › Archivo Clinico
**Permiso necesario:** módulo *Archivo Clínico* habilitado en su perfil.

!!! note "Nota"
    La historia clínica se crea automáticamente cuando Admisión registra al paciente (vea [Pacientes](../admision/pacientes.md)). En Archivo Clínico no se crean historias nuevas: se ubican, se trasladan y se digitalizan las que ya existen.

## ¿Quién usa este módulo?

- **Personal de archivo:** ubica las historias, registra su salida hacia consultorios u otros servicios y su devolución al archivo.
- **Personal encargado de la digitalización:** importa las hojas escaneadas y marca las historias como digitalizadas.
- **Personal autorizado que necesita la historia en papel o en PDF:** descarga la ficha de identificación o la historia completa.

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [HC Electronica](hc-electronica.md) | Ver solo las historias ya digitalizadas y consultar sus hojas escaneadas y el texto reconocido. |
| [Historias Clinicas](historias-clinicas.md) | Buscar cualquier historia, ver su ubicación, descargar el PDF, marcarla como digitalizada e importar su digitalización. |
| [Movimientos de H.C.](movimientos-hc.md) | Registrar el traslado de una historia a otra ubicación y revisar su historial de movimientos. |
| [Personal de Archivo](personal-archivo.md) | Consultar las cuentas de usuario con rol de archivo en el hospital. |

!!! note "Una sola pantalla, tres entradas"
    **HC Electronica**, **Historias Clinicas** y **Movimientos de H.C.** abren la misma pantalla de búsqueda de historias, con las mismas acciones. Solo cambian el título y, en **HC Electronica**, que la lista muestra únicamente historias digitalizadas. Puede trabajar desde la que le resulte más cómoda.

## Flujo típico de trabajo

```mermaid
flowchart LR
    A[Admisión registra al paciente<br/>y se abre la HC] --> B[Archivo busca la HC]
    B --> C[Registrar traslado<br/>a consultorio u otro servicio]
    C --> D[Registrar devolución<br/>al archivo]
    B --> E[Importar digitalización<br/>de las hojas escaneadas]
    E --> F[La HC queda como<br/>Digitalizada]
    F --> G[Consulta en HC Electronica]
```

1. Busque la historia por nombre del paciente, documento o número de HC.
2. Cuando la historia física sale del archivo, registre el traslado con la **Nueva ubicación** (por ejemplo, el consultorio que la solicitó).
3. Cuando la historia regresa, registre otro traslado de vuelta al archivo.
4. Si las hojas de la historia ya fueron escaneadas, use **Digitalización** › **Importar digitalización**. Al importar, la historia queda marcada como **Digitalizada** y aparece en **HC Electronica**.
5. Cuando necesite la historia en papel, descargue **Ficha PDF** o **HC completa**.

!!! warning "Importante"
    Los PDF de la historia clínica contienen información confidencial del paciente. Cada descarga queda registrada en la auditoría del sistema con el nombre del usuario que la hizo.
