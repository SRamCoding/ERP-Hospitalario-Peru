# Defunciones

El módulo **Salud Ambiental** registra los certificados de defunción emitidos en el hospital, con la cadena de causas de muerte codificadas en CIE-10, y lleva el control de su envío a RENIEC.

**Ruta de menú:** Portal Hospital › Salud Ambiental › Defunciones
**Permiso necesario:** módulo *Salud Ambiental* habilitado en su perfil.

## Quién lo usa

- **Personal de Salud Ambiental o de estadística** que registra el certificado y controla su envío.
- El **médico certificador** debe ser un médico con colegiatura y habilitación registradas en Recursos Humanos.

!!! info "Normativa"
    La pantalla se identifica como "SALUD AMBIENTAL · SINADEF / RENIEC". El sistema registra localmente el certificado y su estado de envío; **no** envía la información a SINADEF ni a RENIEC. El envío se realiza por los canales oficiales y luego se marca aquí como enviado.

## Flujo típico de trabajo

1. Haga clic en **Nuevo certificado** y registre los datos del fallecimiento y la cadena causal.
2. Descargue el **PDF** del certificado para su trámite.
3. Cuando el certificado se haya enviado a RENIEC, pulse **Marcar enviado**.

## Vista general de la pantalla

- **Cabecera:** título **Defunciones** y botón **Nuevo certificado**.
- **Filtros:**
    - Tipo de muerte: **Todos**, **NATURAL**, **VIOLENTA**.
    - Estado de envío: **Cualquier estado**, **registrado**, **enviado_reniec**.
- **Tabla** (con el total de certificados), de la fecha de defunción más reciente a la más antigua:

| Columna | Contenido |
|---|---|
| **N.° certificado** | Número generado por el sistema. |
| **Fallecido** | Nombre y DNI. |
| **Fecha** | Fecha y hora de defunción. |
| **Tipo** | NATURAL o VIOLENTA. |
| **Causa A** | Código CIE-10 y descripción de la causa directa. |
| **Médico** | Médico certificador. |
| **Envío** | registrado o enviado_reniec. |
| (acciones) | **PDF** y **Marcar enviado**. |

## Emitir un certificado de defunción

1. Haga clic en **Nuevo certificado**. Se abre el panel **Emitir certificado de defunción**.
2. Complete los campos:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Origen** | Sí | **Emergencia** (por defecto), **Hospitalización** o **Directo (sin origen clínico registrado)**. |
| **ID del origen** | Sí, si el origen es Emergencia u Hospitalización | Identificador interno de la atención de emergencia o de la hospitalización. El paciente se toma de ese registro. |
| **ID del paciente** | Sí, si el origen es Directo | Identificador interno del paciente. |
| **ID del médico certificador** | Sí | Identificador interno del médico. Debe tener profesión Médico, colegiatura (CMP) y habilitación registradas. |
| **Fecha y hora de defunción** | Sí | Fecha y hora del fallecimiento. |
| **Lugar de defunción** | Sí | Texto libre. |
| **Tipo de muerte** | Sí | **Natural** o **Violenta**. |
| **Causa A — directa (CIE-10)** | Sí | Diagnóstico CIE-10 de la causa directa. |
| **Causa B — intermedia (opcional)** | No | Diagnóstico CIE-10. |
| **Causa C — básica (opcional)** | No | Diagnóstico CIE-10. |
| **Causa D — contribuyente (opcional)** | No | Diagnóstico CIE-10. |
| **Observaciones** | No | Texto libre. |

3. Haga clic en **Emitir certificado**. Verá "Certificado de defunción emitido.".

### Cadena causal

| Causa | Significado |
|---|---|
| **A — directa** | Enfermedad o condición que produjo directamente la muerte. |
| **B — intermedia** | Condición que dio origen a la causa A. |
| **C — básica** | Condición que inició la cadena de acontecimientos. |
| **D — contribuyente** | Otra condición que contribuyó a la muerte sin formar parte de la cadena. |

### Muertes violentas

Si elige **Violenta**, aparece el aviso "Las muertes violentas requieren necropsia de ley y derivación a Medicina Legal." y el sistema marca automáticamente que el certificado **requiere necropsia legal** (dato que figura en el PDF).

### Efectos en otros módulos

- Si el origen es **Emergencia**, la atención de emergencia queda con destino **FALLECIDO**.
- Si el origen es **Hospitalización**, la hospitalización pasa a estado **fallecido** y se registra la fecha de salida.

!!! warning "Importante"
    En esta versión, el origen, el paciente, el médico y los diagnósticos se ingresan mediante su identificador interno del sistema, no con un buscador. Solicite esos datos al área correspondiente.

## Descargar el certificado en PDF

Haga clic en **PDF** en la fila. El documento incluye: datos del certificado (número, fecha, lugar, tipo de muerte), datos del fallecido, causas de muerte CIE-10 (A a D), médico certificador con su colegiatura y si requiere necropsia legal.

## Marcar como enviado a RENIEC

1. Haga clic en **Marcar enviado** en la fila del certificado.
2. Verá "Certificado marcado como enviado a RENIEC.". El estado de envío cambia a **enviado_reniec** y el botón desaparece.

## Estados de envío

| Estado | Significado |
|---|---|
| **registrado** | Certificado emitido en el sistema, pendiente de envío. |
| **enviado_reniec** | Marcado como enviado; se guarda la fecha de envío. |

## Validaciones y mensajes frecuentes

- "El médico certificador debe tener colegiatura y habilitación registrada" — el empleado no es médico, no tiene número de colegiatura o no figura como habilitado en Recursos Humanos.
- "Ya existe un certificado de defunción para esta atención" / "… para esta hospitalización" — solo se permite un certificado por origen.
- "Atención de emergencia no encontrada" / "Hospitalización no encontrada" / "Paciente no encontrado" — revise el identificador ingresado.
- "causa_a_id: diagnóstico CIE-10 no encontrado" (o causa B, C, D) — el diagnóstico no existe en el catálogo del hospital.
- "Este certificado ya fue marcado como enviado".
