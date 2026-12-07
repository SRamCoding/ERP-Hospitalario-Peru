# Evolucion del monolito modular: verificacion y limites

## Alcance

Los cinco primeros puntos solicitados son modularidad, seguridad/integridad,
pruebas, rendimiento y tareas asincronas. Esta entrega no equivale a auditar
todos los modulos ni a certificar capacidad de produccion.
Se preservan los cambios que ya estaban en el arbol de trabajo.

## Implementado

- Reglas del periodo mensual en `app/admin/reportes/periods.py`, compartidas
  por HTTP y trabajos. Rechaza meses mal formados y limites que desbordaban datetime.
- Servicio de trabajos separado del router y del calculo de reportes.
- Validacion de identificadores de bases hospitalarias antes de crear engines,
  ejecutar CREATE/DROP DATABASE o migrar. No permite seleccionar `postgres`
  ni la base central por las funciones de negocio de tenants.
- Pools configurables y validados: `DB_POOL_SIZE`, `DB_MAX_OVERFLOW`,
  `TENANT_DB_POOL_SIZE`, `TENANT_DB_MAX_OVERFLOW`, `DB_POOL_TIMEOUT`.
  Se conservan los valores previos por defecto; no se cambia capacidad a ciegas.
- Conteos mensuales por hospital en una sentencia SQL en lugar de tres viajes
  a la base. No implica por si mismo una mejora de latencia medida.
- Redis de pruebas en memoria con fakeredis; se rechaza FLUSHDB con un
  constructor de conexiones reales. Fallback de auditoria en carpeta temporal.
- `scripts/test_unit_safe.py`: credenciales ficticias, broker en memoria y
  barrera de conexiones TCP mediante socket.connect/connect_ex. No es un
  sandbox de seguridad general; integra solo pruebas unitarias.
- Reportes Celery con cola `reports`, limites de tiempo, propietario comprobado
  en cada consulta, expiracion y limite de solicitudes por cuenta. No expone
  excepciones internas de Celery. La autorizacion admin se revalida por HTTP.
- Pantalla mensual compatible con ambos modos; ignora respuestas obsoletas y
  conserva opciones de hospitales al filtrar. Espera acotada de trabajos.

## Verificacion local

Resultado obtenido: 336 pruebas backend y 12 subtests aprobados; 25 pruebas
frontend aprobadas. Compilacion Nuxt completada; presento advertencias por
fuentes externas inaccesibles, iconos con carga en runtime y chunks grandes.
La compilacion no equivale a revision visual/E2E ni garantiza disponibilidad
de fuentes externas en un despliegue sin acceso a Internet.

Desde backend, con dependencias dev instaladas:

```powershell
./venv/Scripts/python.exe scripts/test_unit_safe.py -q
```

Desde frontend:

```powershell
npm test
npm run build
```

fakeredis valida contratos y logica, NO reemplaza pruebas contra Redis real,
PostgreSQL, RabbitMQ ni las pruebas de concurrencia entre procesos.

## Activacion controlada del reporte asincrono

El modo anterior sigue siendo el predeterminado. Antes de cambiarlo:

1. En staging, levantar RabbitMQ/Redis y un worker dedicado:
   `celery -A workers.celery_app worker -Q reports --concurrency=2 --loglevel=info`.
   Usar Linux para los limites de procesos Celery; no certificar Windows como produccion.
2. Configurar `ASYNC_MONTHLY_REPORTS=true` en la API y reiniciar API/worker con
   la misma revision. No se modifico `.env` ni se reiniciaron servicios reales.
3. Verificar POST `/admin/reportes/mensuales/trabajos?month=2026-09` -> 202,
   GET del trabajo -> SUCCESS; comparar el resultado con el endpoint sincrono.
4. Probar otro usuario, sesion revocada, broker caido, expiracion y worker detenido.
5. Si falla, desactivar la variable. El endpoint sincrono sigue disponible.

El broker conserva mensajes hasta su vencimiento (300s). La pantalla espera
aproximadamente 180s mas latencias de red. Un timeout de pantalla no cancela
una tarea ya publicada. El limite de 10s por cuenta limita admision, no es
una cuota completa de capacidad. No se prometen ejecucion exactamente una vez
ni entrega garantizada; el calculo solo lee datos.

## Medicion pendiente contra staging

Docker no estaba accesible al verificar el entorno. No se ejecuto carga
contra hospitales reales ni se aplicaron migraciones.

Ejemplo SOLO para un clon aislado, con usuario de pruebas y datos sinteticos:

```powershell
./venv/Scripts/python.exe scripts/benchmark_readonly.py --base-url http://127.0.0.1:18000 --path '/sigarh/mantenimiento/actividades?limit=20' --requests 100 --concurrency 5 --confirm-isolated-target
```

Si hace falta autenticacion, usar ERP_LOAD_TOKEN y ERP_LOAD_TENANT del proceso,
no argumentos ni archivos versionados. El script no imprime tokens ni cuerpos.
No confundir latencia de respuestas 401/403 con rendimiento de negocio.
Medir primero 5, despues 10/25 usuarios concurrentes; registrar p95, errores,
CPU, memoria, conexiones, consultas lentas y bloqueos. No dimensionar solo con
el numero de usuarios registrados.

Presupuesto aproximado maximo de conexiones por proceso API:
`pool_central + overflow_central + hospitales_activos * (pool_tenant + overflow_tenant)`.
Multiplicar por procesos/replicas y sumar workers, migraciones y conexiones
administrativas. Es un techo potencial, no conexiones abiertas desde el inicio.

## Lo que NO queda cerrado

- Reorganizacion completa de todos los dominios y eliminacion de consultas
  directas en todos los routers.
- Auditoria exhaustiva de permisos, contratos y transacciones de todo el ERP.
- Pruebas de integracion PostgreSQL/Redis/RabbitMQ, E2E navegador y carga real.
- Conversion de todos los PDFs/exportaciones a trabajos con almacenamiento
  privado y descarga autorizada. Solo el reporte mensual se integra aqui.
- Produccion, alta disponibilidad y recuperacion de respaldos (sexto punto,
  no incluido en los cinco solicitados).
