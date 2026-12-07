# Tablero Control

Resumen de la actividad de Medicina Física en una fecha: cupos ofrecidos, cupos usados, sesiones por estado y lista de programaciones. En pantalla se muestra con el título **Tablero de Control**.

**Ruta de menú:** Portal Hospital › Medicina Fisica › Tablero Control
**Permiso necesario:** módulo *Medicina Fisica* habilitado en su perfil.

## Vista general de la pantalla

- Campo **Fecha** (por defecto, hoy). Al cambiarlo, el tablero se actualiza.
- **Tarjetas de resumen:**
    - **Cupos totales**: suma de cupos de todas las programaciones del día.
    - **Cupos usados**: cupos con sesión reservada (no cuenta las canceladas).
    - Una tarjeta por cada estado de sesión presente en el día (por ejemplo **programada**, **atendida**, **no_asistio**) con su cantidad.
- **Programaciones del día:** tabla con **Programa**, **Tecnólogo**, **Turno** (con horario), **Cupos** (usados/totales) y **Estado**.

Si no hay programaciones para la fecha, la tabla muestra "Sin programaciones para esta fecha.".

## Consultar el tablero

1. Seleccione la fecha.
2. Revise las tarjetas y la tabla.

Esta pantalla es solo de consulta. Para reservar o registrar sesiones, use [Sesiones M. Física](sesiones-m-fisica.md).
