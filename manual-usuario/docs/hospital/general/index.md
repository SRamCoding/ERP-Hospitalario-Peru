# General

El módulo **General** permite consultar, desde el Portal Hospital, tres catálogos que usa todo el sistema: los servicios del hospital, los diagnósticos CIE-10 y los paquetes de medicamentos.

**Ruta de menú:** Portal Hospital › General
**Permiso necesario:** módulo *General* habilitado en su perfil.

!!! note "Nota"
    Las tres pantallas son **solo de consulta**. Los catálogos se administran en **SIGARH**: los servicios en **Mantenimiento** y los diagnósticos y paquetes en **General**. Cada pantalla lo recuerda con el texto "Catálogo administrado en SIGARH · … Solo consulta desde aquí." Solo se muestran los registros activos.

## ¿Quién usa este módulo?

- **Médicos y personal asistencial:** buscan el código CIE-10 correcto de un diagnóstico o revisan el contenido de un paquete.
- **Personal administrativo y de admisión:** confirma el código, el departamento y el tiempo de atención de un servicio.

## Submódulos

| Opción del menú | Para qué sirve |
|---|---|
| [Servicios](servicios.md) | Consultar los servicios del hospital, su departamento, piso y tiempo de atención. |
| [Diagnósticos](diagnosticos.md) | Buscar diagnósticos por código CIE-10 o descripción y filtrarlos por capítulo. |
| [Paquetes](paquetes.md) | Consultar los paquetes por especialidad y los medicamentos que contienen. |

## Elementos comunes de las tres pantallas

- **Pestañas:** **Servicios**, **Diagnósticos** y **Paquetes**, para pasar de un catálogo a otro.
- **Actualizar** (en la cabecera): vuelve a cargar la lista.
- **Buscar:** campo de texto y botón **Buscar**. Puede escribir varias palabras: se muestran los registros que contienen todas.
- **Tabla de resultados:** encima se indica el total (por ejemplo, "230 registros"); se muestran 20 por página. Use **Anterior** y **Siguiente** para cambiar de página. Si no hay coincidencias, aparece "Sin resultados."
- **Detalle:** el icono del ojo (Ver detalle) abre un panel debajo de la tabla; **Cerrar** lo oculta.

## Flujo típico de trabajo

1. Abra la pestaña del catálogo que necesita.
2. Escriba el código o el nombre en **Buscar** y haga clic en **Buscar**.
3. Haga clic en el icono del ojo para ver el detalle.
4. Si encuentra un dato incorrecto o falta un registro, solicite la corrección al personal autorizado de SIGARH.

## Validaciones y mensajes frecuentes

- "Servicio no encontrado en este hospital", "Diagnóstico no encontrado en este hospital" o "Paquete no encontrado en este hospital" — El registro ya no está disponible. Haga clic en **Actualizar**.
- "No se pudo completar la operación." — Vuelva a intentarlo.
