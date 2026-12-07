# Farmacotecnia

Registra las órdenes de preparación del área de farmacotecnia: redosificaciones y fórmulas magistrales o galénicas.

**Ruta de menú:** Portal Hospital › Farmacia › Farmacotecnia
**Permiso necesario:** módulo *Farmacia* habilitado en su perfil.

## Vista general de la pantalla

- Barra superior con el selector **Almacén / farmacia**, fechas, cuadro de búsqueda y botón **Buscar**. En esta pantalla esos filtros no cambian el resultado: **Buscar** solo vuelve a cargar la lista con todas las órdenes, de la más reciente a la más antigua.
- Botón **Nueva preparación**.
- Tabla de órdenes registradas.

## Registrar una orden de preparación

1. Haga clic en **Nueva preparación**. Aparece el formulario **Nueva orden de Farmacotecnia**.
2. Complete los campos.
3. Haga clic en **Guardar**. El sistema asigna un número a la orden, cierra el formulario y actualiza la lista.

| Campo | Obligatorio | Descripción |
|---|---|---|
| Tipo de requerimiento (primera lista) | Sí | **REDOSIFICACIÓN** (valor inicial) o **FÓRMULA MAGISTRAL O GALÉNICA**. |
| **Fórmula / preparación** | Recomendado | Descripción de lo que se prepara. |
| Cantidad (campo numérico) | Sí | Debe ser mayor que cero. Valor inicial: 1. |
| **Unidad** | No | Valor inicial: UNIDAD. |
| **Vía de administración** | No | Por ejemplo, oral o endovenosa. |
| **Estabilidad (horas)** | No | Horas que la preparación se mantiene estable. No puede ser negativo. |
| **Conservación** | No | Condiciones de conservación. |
| **Observaciones** | No | Texto libre. |

Las órdenes nuevas quedan en estado **PENDIENTE**.

!!! note "Nota"
    El registro de una orden de farmacotecnia no descuenta stock de medicamentos. Si la preparación consume insumos, regístrelos con una nota en [Salida Farmacia](movimientos-almacen-farmacia.md).

!!! warning "Importante"
    Si la orden no se puede guardar, el formulario sigue abierto y no aparece un mensaje explicativo. Revise que la cantidad sea mayor que cero y vuelva a intentarlo.
