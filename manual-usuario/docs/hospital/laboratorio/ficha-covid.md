# Ficha Covid

Registra las pruebas Covid realizadas a los pacientes (tipo de prueba, muestra y resultado) y permite descargar la ficha en PDF.

**Ruta de menú:** Portal Hospital › Laboratorio › Ficha Covid
**Permiso necesario:** módulo *Laboratorio* habilitado en su perfil. El registro de la ficha también está disponible para el personal que tenga habilitado el módulo *Consulta Externa*.

## Vista general de la pantalla

La pantalla se titula **Laboratorio · Ficha Covid**. En la cabecera están **Actualizar**, **Exportar CSV** y **Agregar**.

### Filtros de búsqueda

| Filtro | Descripción |
|---|---|
| **DNI** | Documento del paciente. |
| **N.° historia** | Historia clínica. |
| **Apellido paterno** | Apellido paterno. |
| **Apellido materno** | Apellido materno. |
| **Fecha** | Fecha de la prueba. |
| **Estado** | Filtra por resultado: **Todos**, **pendiente**, **positivo**, **negativo**, **indeterminado**, **invalido**. |

### Tabla de resultados

Columnas: **Fecha**, **DNI**, **HC**, **Paciente**, **Prueba**, **Muestra**, **Resultado**. En **Acciones**:

- Icono del ojo (Ver): abre la ficha para editarla.
- Icono de descarga: descarga la ficha en PDF.

## Registrar una ficha Covid

1. Pulse **Agregar**. Se abre el panel **Ficha Covid**.
2. En **Buscar paciente por DNI, HC o apellidos** escriba al menos 2 caracteres y pulse **Buscar paciente**.
3. Haga clic en el paciente correcto.
4. Complete:

    | Campo | Obligatorio | Descripción |
    |---|---|---|
    | **Fecha** | Sí | Fecha de la prueba. Por defecto, hoy. |
    | **Tipo de prueba** | Sí | Por ejemplo, prueba antigénica o molecular (texto libre, máximo 100 caracteres). |
    | **Muestra** | Sí | Tipo de muestra tomada (texto libre, máximo 100 caracteres). |
    | **Resultado** | Sí | **pendiente** (por defecto), **positivo**, **negativo**, **indeterminado** o **invalido**. |
    | **Observaciones** | No | Notas adicionales. |

5. Pulse **Guardar ficha** (se activa al elegir un paciente). Aparece "Ficha guardada."

## Actualizar el resultado de una ficha

Cuando la prueba se registró como **pendiente**, actualice el resultado cuando esté disponible:

1. Busque la ficha y pulse el icono del ojo.
2. Cambie **Resultado** y, si corresponde, **Observaciones**.
3. Pulse **Guardar ficha**.

## Descargar la ficha en PDF

Pulse el icono de descarga en la fila. El PDF **Ficha Covid** incluye: paciente, documento, historia, fecha, tipo de prueba, muestra, resultado, observaciones y quién la registró.

## Resultados posibles

| Resultado | Significado |
|---|---|
| **pendiente** | Prueba tomada, resultado aún no disponible. |
| **positivo** | Resultado positivo. |
| **negativo** | Resultado negativo. |
| **indeterminado** | Resultado no concluyente. |
| **invalido** | La prueba no fue válida (por ejemplo, debe repetirse). |

El resultado puede cambiarse en cualquier momento editando la ficha.

## Validaciones y mensajes frecuentes

- "No se encontraron pacientes. Regístrelo primero en Gestión de Pacientes." — El paciente no existe en el sistema.
- "La ficha cambió; vuelva a cargarla" — Otro usuario modificó la ficha mientras usted la editaba. Cierre, pulse **Actualizar** y ábrala de nuevo.
- "Acote los filtros: el reporte admite hasta 10000 registros" — Al exportar CSV, agregue filtros.
