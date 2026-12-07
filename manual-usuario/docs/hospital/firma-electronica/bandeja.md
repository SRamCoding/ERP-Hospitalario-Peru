# Bandeja

La **Bandeja de Firma** reúne los documentos clínicos a cargo del médico que aún no tienen firma electrónica, y permite consultar la trazabilidad de las firmas registradas.

**Ruta de menú:** Portal Hospital › Firma Electronica › Bandeja
**Permiso necesario:** módulo *Firma Electronica* habilitado en su perfil. Para ver documentos pendientes, además, cuenta médica vinculada a su ficha de empleado.

## Vista general de la pantalla

La pantalla se titula **Bandeja de Firma**. Encima del título se lee *FIRMA ELECTRÓNICA · LEY N.° 30024 (RENHICE) / LEY N.° 27269*. En la cabecera está el botón **Actualizar**.

Hay dos pestañas:

| Pestaña | Contenido |
|---|---|
| **Pendientes de firma** | Atenciones a su cargo que siguen en borrador. Se abre por defecto. |
| **Trazabilidad** | Libro de firmas registradas en el hospital. |

## Pestaña Pendientes de firma

Texto de ayuda en pantalla: *"Documentos clínicos a su cargo que aún no tienen firma electrónica. La firma se aplica solo con cuenta médica vinculada, colegiatura habilitada y N.° CMP/colegiatura registrado."*

Cada documento aparece como una tarjeta con:

- El origen: **Consulta Externa** o **Emergencia**.
- El nombre del paciente y, entre paréntesis, su DNI.
- La fecha y hora de registro de la atención.
- Un resumen con el inicio del motivo de consulta (o *"Sin motivo registrado."*).
- El botón **Firmar electrónicamente**.

Las tarjetas se ordenan de la más antigua a la más reciente.

**Qué documentos aparecen:**

- **Consulta Externa**: atenciones médicas en borrador de las citas en las que usted es el médico programado.
- **Emergencia**: atenciones de emergencia en borrador asignadas a usted o que aún no tienen médico asignado.

Si no hay documentos, aparece *"No tiene documentos pendientes de firma."* La lista también aparece vacía si su cuenta no es una cuenta médica vinculada a una ficha de empleado.

### Firmar desde la Bandeja

1. Ubique la tarjeta del paciente.
2. Haga clic en **Firmar electrónicamente**.
3. El sistema pregunta: *"¿Confirma la firma electrónica de la atención de <paciente>? Esta acción no se puede deshacer."* Confirme.
4. El sistema aplica las mismas verificaciones que el cierre de la atención (datos clínicos completos, antecedentes, triaje, diagnósticos, documentos de las órdenes, médico habilitado y PIN de firma).
5. Si todo es correcto, aparece *"Documento firmado electrónicamente."*, la tarjeta sale de la lista y la firma se registra en **Trazabilidad**.

!!! warning "Importante"
    La firma exige el **PIN de firma** del médico, pero esta pantalla no muestra un campo para escribirlo. Por eso, al confirmar, el sistema responde *"Ingresa tu PIN de firma."* (o *"Configura tu PIN de firma en Mi Perfil antes de continuar."* si aún no lo configuró) y la atención no se firma. Para firmar una atención de Consulta Externa, ábrala desde **Registro de atenciones** o desde la [Bandeja electronica](../consulta-externa/bandeja-electronica.md) y use **Cerrar atención**, que sí pide el PIN (ver [Cerrar (firmar) la atención](../consulta-externa/atencion-medica.md#cerrar-firmar-la-atencion)).

## Pestaña Trazabilidad

1. Haga clic en **Trazabilidad**.
2. Se muestra el título *"N firmas registradas"* y una tabla con todas las firmas del hospital, de la más reciente a la más antigua.

| Columna | Contenido |
|---|---|
| **Fecha** | Fecha y hora de la firma. |
| **Tipo** | **Consulta Externa** o **Emergencia**. |
| **Paciente** | Nombre y DNI. |
| **Firmante** | Médico que firmó. |
| **Colegiatura** | Número de CMP o colegiatura. |
| **SHA-256** | Primeros caracteres del código de verificación del contenido firmado. Pase el cursor sobre él para ver el código completo. |

Si aún no hay firmas, la tabla muestra *"Sin firmas registradas todavía."*

!!! note "Nota"
    Esta pestaña lista las firmas aplicadas desde la Bandeja de Firma. Las atenciones cerradas con **Cerrar atención** guardan su propia evidencia (médico, colegiatura, fecha y código de verificación), que se ve en la propia atención y en su **Ficha PDF**.

## Validaciones y mensajes frecuentes

Al firmar, la Bandeja puede devolver los mismos mensajes que el cierre de la atención, entre ellos:

- *"Ingresa tu PIN de firma."* — Ver el aviso **Importante** de arriba.
- *"Configura tu PIN de firma en Mi Perfil antes de continuar."* — Configure su PIN (ver [Configurar el PIN de firma](../consulta-externa/atencion-medica.md#configurar-el-pin-de-firma)).
- *"Solo el médico programado con colegiatura y habilitación registrada puede modificar o cerrar la atención."* — Usted no es el médico responsable o le faltan datos de colegiatura.
- *"Complete los datos clínicos: ..."*, *"Registre al menos un diagnóstico CIE-10."*, *"Complete el documento de ... antes del cierre."* — Abra la atención y complete lo indicado.
- *"Esta atención ya está cerrada."* — Otra persona o usted mismo ya la cerró. Pulse **Actualizar**.
- *"Documento no encontrado"* — La atención ya no existe o no pertenece a este hospital.
- *"No se pudo completar la operación."* — Error general; pulse **Actualizar** e intente de nuevo.

## Consejos

!!! tip "Consejo"
    Use la pestaña **Pendientes de firma** como lista de control de las atenciones que dejó en borrador, y ciérrelas desde la propia atención.
