# Ficha Covid

Registro de las pruebas Covid realizadas a los pacientes: fecha, tipo de prueba, muestra y resultado. Es el mismo registro que usa Laboratorio, accesible también desde Consulta Externa.

**Ruta de menú:** Portal Hospital › Consulta Externa › Ficha Covid
**Permiso necesario:** módulo *Consulta Externa* (o *Laboratorio*) habilitado en su perfil.

## Vista general de la pantalla

La pantalla se titula **Laboratorio · Ficha Covid**. En la cabecera están los botones **Actualizar**, **Exportar CSV** y **Agregar**. Debajo aparecen pestañas del módulo de Laboratorio (**Órdenes**, **Movimientos**, **Cupos**, **Ficha Covid**); las demás pestañas solo funcionan si tiene habilitado el módulo de Laboratorio.

**Panel de búsqueda**

| Filtro | Descripción |
|---|---|
| **DNI** | Documento del paciente (búsqueda parcial). |
| **N.° historia** | Número de historia clínica. |
| **Apellido paterno** | Apellido paterno. |
| **Apellido materno** | Apellido materno. |
| **Fecha** | Fecha de la ficha. |
| **Estado** | Resultado: **Todos**, pendiente, positivo, negativo, indeterminado o invalido. |

Use **Buscar** para aplicar los filtros y **Limpiar** para borrarlos.

**Tabla de resultados** (título *Ficha Covid · N registros*). Puede elegir cuántas filas ver con **Mostrar** (10, 20 o 50) y moverse con **Anterior** y **Siguiente**.

| Columna | Contenido |
|---|---|
| **Fecha** | Fecha de la prueba. |
| **DNI** | Documento del paciente. |
| **HC** | Historia clínica. |
| **Paciente** | Nombre completo. |
| **Prueba** | Tipo de prueba. |
| **Muestra** | Tipo de muestra. |
| **Resultado** | Resultado registrado. |
| **Acciones** | Icono del ojo (abrir/editar) e icono de descarga (reporte PDF). |

## Registrar una ficha Covid

1. Haga clic en **Agregar**. Se abre el panel **Ficha Covid**.
2. En **Buscar paciente por DNI, HC o apellidos**, escriba al menos 2 caracteres y pulse **Buscar paciente**.
3. Haga clic en el paciente de la lista. Se muestran sus datos (HC, sexo, nacimiento, teléfono).
4. Complete los campos (ver tabla).
5. Haga clic en **Guardar ficha**. Aparece *"Ficha guardada."*

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Fecha** | Sí | Por defecto, la fecha de hoy. |
| **Tipo de prueba** | Sí | Hasta 100 caracteres. |
| **Muestra** | Sí | Hasta 100 caracteres. |
| **Resultado** | Sí | pendiente (por defecto), positivo, negativo, indeterminado o invalido. |
| **Observaciones** | No | Hasta 4000 caracteres. |

El botón **Guardar ficha** se activa solo cuando hay un paciente elegido. Para salir sin guardar, haga clic en **Cerrar**.

## Editar una ficha

1. En la tabla, haga clic en el icono del ojo de la ficha.
2. Se abre el panel con los datos cargados.
3. Modifique lo necesario (por ejemplo, el **Resultado** cuando llegue) y haga clic en **Guardar ficha**.

## Descargar el reporte PDF

Haga clic en el icono de descarga de la fila. Se descarga el reporte de la ficha en PDF.

## Exportar a CSV

Haga clic en **Exportar CSV** para descargar las fichas que cumplen los filtros aplicados.

!!! note "Nota"
    La exportación a CSV requiere tener habilitado el módulo de Laboratorio. Con solo Consulta Externa puede aparecer un error de permisos.

## Validaciones y mensajes frecuentes

- *"No se encontraron pacientes. Regístrelo primero en Gestión de Pacientes."* — El paciente no existe; regístrelo en Admisión.
- *"La ficha cambió; vuelva a cargarla"* — Otra persona modificó la ficha mientras usted la editaba. Cierre el panel, pulse **Actualizar** y vuelva a abrirla.
- *"No se pudo completar la operación."* — Error general; vuelva a intentarlo.
