# Guardias Valorizadas

Registra las **tarifas** (importe en soles) de cada [tipo de guardia](tipos-de-guardia.md), con su período de vigencia y su sustento. Una tarifa puede aplicarse a todo el personal o limitarse a un [grupo ocupacional](grupos-ocupacionales.md) y/o a un [nivel remunerativo](niveles-remunerativos.md). El detalle del rol de turno usa estas tarifas para estimar el valor por empleado, fecha y horario.

**Ruta de menú:** Portal SIGARH › Mantenimiento › Guardias Valorizadas
**Permiso necesario:** submódulo *Guardias Valorizadas* del módulo *Mantenimiento*. Para crear, editar o eliminar, además, el permiso de acción **Administrar Mantenimiento**.

!!! info "Normativa"
    La pantalla cita el **D.S. 232-2017-EF** («Tarifas por modalidad y nivel del trabajador») e invita a consultar los importes publicados en los artículos 3–5 del decreto mediante el enlace **Ver tablas en publicación estatal**. Como se indica en pantalla, **RR. HH. debe validar el derecho y la ejecución antes de pagar**.

## Vista general de la pantalla

La pantalla se titula **Guardias Valorizadas**.

- **Botón de cabecera**: **Nueva Guardia**.
- **Tarjetas de resumen**: **Total**, **Activas** e **Inactivas**.
- **Buscador**: «Buscar modalidad, grupo o nivel...» (busca por el nombre del tipo de guardia, del grupo ocupacional o del nivel).
- **Filtros**: **Todos**, **Activas**, **Inactivas** y **Limpiar**.
- **Tabla** con las columnas:

| Columna | Contenido |
|---|---|
| **Tipo de Guardia** | Tipo al que corresponde la tarifa. |
| **Grupo Ocupacional** | Grupo al que se limita, o «-» si aplica a todos. |
| **Nivel Remunerativo** | Nivel al que se limita, o «-» si aplica a todos. |
| **Valor** | Importe en soles, por ejemplo «S/ 250.00». |
| **Vigencia** | Fecha de inicio y fecha de cierre («Sin fecha de cierre» si sigue vigente). |
| **Estado** | **Activo** o **Inactivo**. |
| **Acciones** | El icono del ojo (**Consultar tarifa**) y, solo para tarifas cuya vigencia aún no ha empezado, el icono de la papelera (eliminar). |

## Crear una tarifa

1. Haga clic en **Nueva Guardia**. Se abre **Crear Guardia Valorizada**.
2. Complete los campos.
3. Haga clic en **Crear Guardia**, o en **Crear y otro**.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tipo de Guardia** | Sí | Tipo de guardia al que corresponde la tarifa. |
| **Valor (S/)** | Sí | Importe en soles, mayor a 0, con hasta 2 decimales. |
| **Grupo Ocupacional** | No | Limita la tarifa a un grupo, o **Sin grupo** para todos. |
| **Nivel Remunerativo** | No | Limita la tarifa a un nivel, o **Sin nivel** para todos. |
| **Vigente desde** | Sí | Fecha de inicio. Por defecto, la fecha de hoy. |
| **Vigente hasta** | No | Fecha de cierre. «Vacío = sigue vigente.» No puede ser anterior a **Vigente desde**. |
| **Sustento** | Sí | «Base normativa o documento que sustenta este importe». Hasta 2000 caracteres. |
| **Guardia Activa** | — | Estado. |

### Cómo se elige la tarifa aplicable

Puede tener varias tarifas para el mismo tipo de guardia. Para un empleado y una fecha, el sistema usa la tarifa vigente más específica, en este orden:

1. la que coincide con su **grupo ocupacional y su nivel remunerativo**;
2. la que coincide solo con su **grupo ocupacional**;
3. la que coincide solo con su **nivel remunerativo**;
4. la **general** (sin grupo ni nivel).

Por eso no se permiten dos tarifas activas con la misma combinación (tipo, grupo y nivel) y fechas superpuestas.

## Consultar o modificar una tarifa

1. Haga clic en el icono del ojo (**Consultar tarifa**). Se abre **Consultar Guardia Valorizada** («Importe, ámbito de aplicación y sustento de la tarifa»).
2. Si la vigencia **aún no ha empezado**, puede modificar todos los campos y hacer clic en **Guardar Cambios**.
3. Si la vigencia **ya empezó**, la pantalla muestra: «Esta tarifa ya inició su vigencia. Para cambiar el importe, cierra su período y crea una nueva tarifa con el sustento correspondiente.» Todos los campos quedan bloqueados excepto **Vigente hasta**.

### Cerrar una tarifa vigente y reemplazarla

1. Abra la tarifa con **Consultar tarifa**.
2. Indique la fecha de cierre en **Vigente hasta** (hoy o una fecha futura; no se puede cerrar con fecha pasada).
3. Haga clic en **Guardar Cambios**.
4. Cree una tarifa nueva con **Nueva Guardia**, con **Vigente desde** posterior a ese cierre y su nuevo **Sustento**.

## Eliminar una tarifa

Solo pueden eliminarse las tarifas cuya vigencia todavía no empezó: haga clic en el icono de la papelera y confirme. Las tarifas con vigencia iniciada se conservan siempre.

## Validaciones y mensajes frecuentes

- "El tipo de guardia es requerido" — elija el **Tipo de Guardia**.
- "El valor debe ser mayor a 0" — ingrese un importe positivo.
- "La fecha de vigencia es requerida" — complete **Vigente desde**.
- "El sustento es requerido" — escriba el **Sustento**.
- "La vigencia final no puede ser anterior a la inicial" — corrija **Vigente hasta**.
- "Existe una tarifa para esa combinación con vigencia superpuesta" — ya hay otra tarifa activa para el mismo tipo, grupo y nivel en esas fechas. Cierre la anterior o ajuste las fechas.
- "La tarifa ya inició su vigencia; cierre su período y cree una nueva tarifa" — solo puede cambiar **Vigente hasta**.
- "No se puede cerrar una tarifa retroactivamente" — la fecha de cierre no puede ser anterior a hoy.
- "Una tarifa con vigencia iniciada debe conservarse" — no se puede eliminar.
- "No se pudieron cargar los catálogos de guardias" — vuelva a abrir la pantalla.

## Consejos

Puede tener diferentes valores para el mismo tipo de guardia según el grupo ocupacional o el nivel remunerativo.
