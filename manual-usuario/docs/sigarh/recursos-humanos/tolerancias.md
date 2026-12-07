# Tolerancias

Reglas que definen cuántos minutos de retraso no se cuentan como tardanza, según la dependencia y el grupo ocupacional del trabajador. El [Registro de Asistencia](registro-de-asistencia.md) usa estas reglas para calcular la tardanza.

**Ruta de menú:** Portal SIGARH › Recursos Humanos › Tolerancias
**Permiso necesario:** submódulo *Tolerancias* del módulo *Recursos Humanos* habilitado en su perfil.

## Vista general de la pantalla

La pantalla **Tolerancias** («Márgenes de tardanza permitidos por dependencia y grupo ocupacional») tiene:

- **Tarjetas de resumen**: **Reglas**, **Activas**, **Inactivas** y **Tolerancia media** (promedio de minutos de entrada de las reglas activas).
- **Buscador** «Buscar por dependencia o grupo...» y filtros **Todas**, **Activas**, **Inactivas**.
- **Tabla** con las columnas **Regla** (nombre, o «Regla de tolerancia» si no tiene nombre), **Dependencia**, **Grupo ocupacional**, **Tol. entrada**, **Tol. diaria**, **Estado** (**Activa** / **Inactiva**) y **Acciones** (icono del lápiz **Editar** e icono de la papelera **Eliminar**).
- El botón **Nueva Tolerancia** en la cabecera.

## Crear una regla de tolerancia

1. Haga clic en **Nueva Tolerancia**. Se abre **Crear Tolerancia**.
2. En **Ámbito de la Regla**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Dependencia** | Sí | Dependencia a la que aplica la regla (solo dependencias activas). |
| **Grupo ocupacional** | Sí | Grupo ocupacional al que aplica la regla. |
| **Nombre de la regla** | No | Opcional. Ej.: Tolerancia médicos consulta externa. |

3. En **Márgenes de Tolerancia**, complete:

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Tolerancia de entrada (min)** | No | Margen tras la hora de entrada programada antes de marcar tardanza. No puede ser negativo. |
| **Tolerancia diaria acumulada (min)** | No | Tope de minutos tolerados en el día para el grupo. No puede ser negativo. |
| **Regla Activa** | — | Interruptor. Viene encendido. |

4. Haga clic en **Crear** o en **Crear y otro**.

## Editar o eliminar una regla

- Para editar, haga clic en el icono del lápiz, cambie los datos y haga clic en **Guardar Cambios**.
- Para eliminar, haga clic en el icono de la papelera y confirme «Eliminar esta regla de tolerancia?».

## ¿Qué regla se aplica a cada trabajador?

1. Si el trabajador tiene una **Dependencia** registrada en su ficha, se usa la regla activa de esa dependencia para su grupo ocupacional.
2. Si no existe, se usa una regla activa de su grupo ocupacional que no tenga dependencia asignada.
3. Si no hay ninguna regla, la tolerancia es 0.

En el cálculo de la tardanza solo interviene la **Tolerancia de entrada**: Tardanza = (entrada real − programada) − tolerancia de entrada.

!!! warning "Importante"
    Debe existir una sola regla activa por dependencia y grupo ocupacional. Cambiar una tolerancia no recalcula los registros de asistencia anteriores, solo los nuevos.

!!! tip "Consejo"
    Mantenga valores realistas (5–15 min). Una tolerancia muy alta desvirtúa el control de puntualidad.

## Validaciones y mensajes frecuentes

- «La dependencia es requerida» — elija una dependencia.
- «El grupo ocupacional es requerido» — elija un grupo ocupacional.
- «Los minutos no pueden ser negativos» — use 0 o un número positivo.
