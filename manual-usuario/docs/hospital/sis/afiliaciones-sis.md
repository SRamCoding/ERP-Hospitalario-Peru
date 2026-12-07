# Afiliaciones SIS

Muestra la lista de pacientes del hospital que tienen el SIS registrado como seguro en Admisión. Es solo de consulta.

**Ruta de menú:** Portal Hospital › SIS › Afiliaciones SIS
**Permiso necesario:** módulo *SIS* habilitado en su perfil.

## Vista general de la pantalla

- Filtro **Paciente o DNI** y botón **Buscar**.
- Aviso: "Pacientes con seguro SIS registrado en Admisión. Para editar la afiliación, ve a Admisión → Pacientes."
- Tabla con el total (***n* afiliados**), 20 por página, ordenada por apellido paterno:

| Columna | Contenido |
|---|---|
| **Paciente** | Nombre completo. |
| **DNI** | DNI del paciente. Si no tiene, muestra **NN**. |
| **H.C.** | Número de historia clínica. |
| **Seguro** | Tipo de seguro registrado en Admisión. |
| **N.° afiliación** | Número de afiliación registrado. |
| **Estado** | **Activo** o **Inactivo**, según el registro del paciente. |

Use **Anterior** y **Siguiente** para cambiar de página, y **Actualizar** (cabecera) para recargar.

## Buscar un paciente afiliado

1. Escriba en **Paciente o DNI** el DNI, el nombre o los apellidos. Si escribe varias palabras, el paciente debe coincidir con todas.
2. Haga clic en **Buscar**.

## Corregir los datos de afiliación

Esta pantalla no permite editar. Para registrar o corregir el seguro o el número de afiliación de un paciente, hágalo en Portal Hospital › Admisión › **Pacientes**.

!!! note "Nota"
    La lista incluye a los pacientes cuyo tipo de seguro registrado contiene la palabra "SIS". El sistema no consulta en línea la base de datos del SIS: muestra lo registrado en Admisión.

## Validaciones y mensajes frecuentes

- "Sin pacientes con seguro SIS registrado." — Ningún paciente coincide con la búsqueda o no hay pacientes con SIS registrado.
