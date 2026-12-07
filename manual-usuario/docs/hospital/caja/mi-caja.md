# Mi Caja

Permite al cajero abrir y cerrar su turno de caja. Mientras el turno está abierto muestra el resumen de cobros por forma de pago; al cerrarlo, el sistema compara el efectivo esperado con el efectivo contado.

**Ruta de menú:** Portal Hospital › Caja › Mi Caja
**Permiso necesario:** módulo *Caja* habilitado en su perfil. Su usuario debe estar vinculado a un empleado del hospital.

## Vista general de la pantalla

La pantalla cambia según la situación de su turno:

- **Sin turno abierto**: se muestra el formulario **Abrir turno de caja**. Si antes cerró un turno, debajo aparece el recuadro **Último cierre**.
- **Con turno abierto**: se muestra el recuadro **Turno abierto — *nombre de la caja*** con el resumen de cobros, y debajo el formulario **Cerrar turno**.

Mientras carga, verá el texto "Cargando turno...".

## Abrir un turno

1. En **Caja**, seleccione la caja física donde trabajará.
2. En **Monto de apertura S/**, escriba el efectivo con el que inicia (fondo de caja). Puede ser 0.
3. Si lo necesita, escriba **Observaciones**.
4. Haga clic en **Abrir turno**.

Aparece el mensaje "Turno abierto." y la pantalla pasa a mostrar el turno.

| Campo | Obligatorio | Descripción |
|---|---|---|
| **Caja** | Sí | Caja física activa del hospital. |
| **Monto de apertura S/** | Sí | Efectivo inicial. Mínimo 0. |
| **Observaciones** | No | Hasta 2000 caracteres. |

## Revisar el turno abierto

El recuadro **Turno abierto** muestra:

- El número del turno (en una etiqueta a la derecha).
- **Cajero**, la fecha y hora de apertura (en hora UTC) y el **Monto de apertura S/**.
- Una tabla con **Forma de pago**, **Cobros** (cantidad) y **Total S/**. Solo cuenta los cobros vigentes; los anulados no se suman. Si aún no cobró nada, dice "Sin cobros todavía en este turno."

## Cerrar el turno

1. Cuente el efectivo que tiene en caja.
2. En **Monto contado en caja S/**, escriba ese monto.
3. Si lo necesita, escriba **Observaciones**.
4. Haga clic en **Cerrar turno**.

Aparece el mensaje "Turno cerrado." y el recuadro **Último cierre** con:

- **Apertura S/**: el fondo inicial.
- **Sistema S/**: lo que debería haber en efectivo = monto de apertura + cobros en **Efectivo** vigentes del turno.
- **Declarado S/**: lo que usted contó.
- **Diferencia S/**: declarado − sistema. Se muestra en verde si es cero y en rojo si hay faltante o sobrante.

!!! note "Nota"
    Solo los cobros con forma de pago **Efectivo** se comparan con el dinero contado. Los cobros con **Tarjeta**, **Transferencia** o **Seguro** aparecen en el resumen pero no forman parte del cálculo de la diferencia.

!!! warning "Importante"
    Después de cerrar el turno ya no podrá anular los cobros de ese turno. Revise **Comprobantes de Pago** antes de cerrar.

## Validaciones y mensajes frecuentes

- "La cuenta debe estar vinculada a un empleado para operar Caja" — Su usuario no está asociado a un empleado. Pida al administrador que lo vincule.
- "Esta caja ya tiene un turno abierto" — Otro cajero está usando esa caja. Elija otra caja o pida que cierren el turno.
- "Ya tiene un turno abierto en otra caja; ciérrelo antes de abrir uno nuevo" — Cada cajero puede tener un solo turno abierto a la vez.
- "Este turno ya está cerrado" — El turno ya se cerró (por ejemplo, desde otra pestaña). Actualice la página.
