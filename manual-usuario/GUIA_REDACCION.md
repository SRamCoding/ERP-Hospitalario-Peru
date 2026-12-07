# Guía de redacción — Manuales de usuario ERP Hospitalario

Esta guía la siguen todas las personas (o agentes) que escriben páginas del manual.
El manual se publica con **MkDocs + Material for MkDocs**.

## Público y tono

- Lectores: personal del hospital (admisionistas, médicos, enfermeras, cajeros,
  farmacéuticos, personal de RR.HH., administradores). **No son desarrolladores.**
- Español neutro de Perú, en segunda persona de cortesía ("usted" implícito, verbos
  en imperativo: "Haga clic en **Guardar**", "Seleccione el paciente").
- Frases cortas. Un paso = una acción.

## Regla de oro: solo lo que el sistema realmente hace

- Todo lo que se documenta debe salir del código de la pantalla (archivos `.vue`
  de `frontend/pages` y `frontend/components`, y si hace falta el `schemas.py` /
  `service.py` del backend para saber qué campos son obligatorios, qué
  validaciones existen y qué mensajes devuelve).
- Usar **exactamente** los textos visibles de la interfaz: nombres de menú,
  títulos, etiquetas de campos, textos de botones, nombres de pestañas y de
  estados. Escribirlos en **negrita**.
- Si algo no está claro en el código, **no se inventa**: se omite.
- Nunca incluir: contraseñas, usuarios reales, UUIDs, rutas de archivos de código,
  nombres de tablas, nombres de funciones, endpoints, detalles de despliegue.
  Sí se puede mencionar la ruta de la URL dentro del sistema solo si ayuda
  (ej. `/app/admision/pacientes`), pero preferir la ruta de menú.

## Estructura de cada página (un archivo por submódulo o por pantalla relevante)

```markdown
# <Nombre del submódulo tal como aparece en el menú>

<1–2 frases: para qué sirve.>

**Ruta de menú:** Portal Hospital › Admisión › Pacientes
**Permiso necesario:** módulo *Admisión* habilitado en su perfil.

## Vista general de la pantalla
<Qué se ve: filtros, tabla y sus columnas, botones de la cabecera, pestañas.>

## <Tarea 1: p. ej. Registrar un paciente nuevo>
1. ...
2. ...

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo de documento** | Sí | DNI, CE, Pasaporte... |

## <Tarea 2 ...>

## Estados  (si aplica: tabla Estado | Significado | Qué se puede hacer)

## Validaciones y mensajes frecuentes
- "<mensaje real>" — qué significa y cómo resolverlo.

## Consejos   (opcional)
```

- Usar admonitions de Material cuando aporten:
  `!!! tip "Consejo"`, `!!! warning "Importante"`, `!!! note "Nota"`,
  `!!! info "Normativa"` (para referencias MINSA/SUSALUD/leyes que el propio
  sistema cita en pantalla o en el código).
- Para flujos con varias etapas puede usarse un diagrama Mermaid
  (` ```mermaid ` con `flowchart LR` o `stateDiagram-v2`). Máximo uno por página.
- Teclas/botones: **Guardar**, **Nuevo**, iconos descritos con palabras
  ("el icono del lápiz (Editar)").
- Enlaces entre páginas: rutas relativas `.md` (ej. `[Pacientes](../admision/pacientes.md)`).
  Solo enlazar a archivos que existan o que estén en su propia lista asignada.

## Archivo índice de cada módulo

Cada carpeta de módulo tiene un `index.md`: qué hace el módulo, quién lo usa,
lista de submódulos (con enlace), y el flujo típico de trabajo de punta a punta.

## Nombres de archivo

kebab-case sin tildes: `programacion-medica.md`, `citas-por-confirmar.md`.
