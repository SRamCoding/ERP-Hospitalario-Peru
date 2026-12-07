# Catalogo de Servicios

Permite consultar el tarifario del hospital: los servicios activos con su precio, especialidad y seguro. Es solo de consulta.

**Ruta de menú:** Portal Hospital › Fact - Config › Catalogo de Servicios
**Permiso necesario:** módulo *Fact - Config* habilitado en su perfil.

## Vista general de la pantalla

- Botón **Actualizar** en la cabecera: vuelve a cargar la lista.
- Aviso "Catálogo administrado en SIGARH · Config. Financiera. Solo consulta desde aquí."
- Filtros:
    - **Buscar**: nombre o código del servicio.
    - **Tipo de servicio**: **Todos**, **Consulta externa**, **Apoyo al diagnóstico**, **Hospitalización** o **Emergencia**.
- Botón **Buscar**.
- Tabla con el total de registros, 20 por página, ordenada por nombre del servicio:

| Columna | Contenido |
|---|---|
| **Código** | Código del servicio. |
| **Servicio** | Descripción del servicio. |
| **Tipo** | Tipo de servicio. |
| **Especialidad** | Especialidad a la que aplica la tarifa. |
| **Seguro** | Seguro al que aplica. Si dice **General**, la tarifa vale para cualquier seguro. |
| **Precio S/** | Precio de la tarifa. |
| (sin título) | Icono del ojo (Ver detalle). |

Use **Anterior** y **Siguiente** para cambiar de página.

## Buscar un servicio

1. Escriba en **Buscar** el nombre o código del servicio. Si escribe varias palabras, el servicio debe coincidir con todas.
2. Si lo desea, elija un **Tipo de servicio**.
3. Haga clic en **Buscar**.

## Ver el detalle de una tarifa

1. Haga clic en el icono del ojo.
2. Debajo de la tabla aparece la ficha con **Código**, **Tipo de servicio**, **Especialidad** (o "Sin especialidad"), **Seguro** (o "Tarifa general (todo seguro)") y el **Precio S/**.
3. Haga clic en **Cerrar** para ocultarla.

## Relación con Caja

Caja usa este tarifario para calcular el cargo de las consultas externas (tipo **Consulta externa**) y de las atenciones de emergencia (tipo **Emergencia**). Busca la tarifa más específica en este orden:

1. Tarifa de la especialidad y del seguro del paciente.
2. Tarifa del seguro, sin especialidad.
3. Tarifa de la especialidad, sin seguro.
4. Tarifa general (sin especialidad ni seguro).

El seguro del paciente se reconoce cuando la fuente de financiamiento registrada en la cita o en la admisión de emergencia tiene exactamente el mismo nombre que un seguro configurado. Si en la cuenta del paciente aparece "(sin tarifa configurada)", falta una tarifa en este catálogo. Vea [Cuentas](../caja/cuentas.md).

## Validaciones y mensajes frecuentes

- "Sin resultados." — Ninguna tarifa activa coincide con la búsqueda.
- "Tarifa de servicio no encontrada en este hospital" — La tarifa ya no está disponible. Haga clic en **Actualizar**.
