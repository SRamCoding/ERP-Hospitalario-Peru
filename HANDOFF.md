# ERP Hospitalario — Contexto de entrega (handoff)

### Actualización: diseño PDF de receta (2026-09-25)

- `backend/app/hospital/farmacia/receta_pdf.py` presenta la receta en A4 vertical,
  con tarjetas azul/blanco, datos del paciente, atención clínica y tabla de siete
  columnas. La segunda sección/página aparece cuando hay instrucciones por
  medicamento. Tablas de prescripción sin filas partidas, encabezados repetidos,
  encabezado institucional y pie con espacio reservado en todas las páginas.
- `farmacia/service.py::receta_pdf` conserva las consultas y delega el renderizado;
  se mantiene `GET /app/farmacia/recetas/{rid}/pdf`. Sin cambios de modelos ni API.
- El modelo Receta no tiene indicaciones generales, observaciones ni vigencia:
  las primeras dos secciones se omiten y la vigencia muestra un guion. Se utiliza
  el logo configurado del tenant. Especialidad real de programación, con servicio
  como alternativa; no se inventan instrucciones ni datos clínicos.
- Verificación: tres pruebas de renderizado (1/2/6/10/12/40 medicamentos, textos
  largos y receta sin instrucciones), tres pruebas existentes de Farmacia,
  compilación/importación, revisión visual y endpoint real HTTP 200. Backend
  reiniciado correctamente. Ejemplos en `backend/tmp/receta-diseno/`.
- Reproducir fixtures/pruebas desde backend con `PYTHONPATH=.`:
  `venv/Scripts/python.exe tests/unit/test_receta_pdf_render.py`.

Este documento es para otro desarrollador (y su propia IA) que va a continuar
exactamente el mismo trabajo, en el mismo servidor. Resume qué es el
proyecto, cómo está desplegado realmente, qué convenciones se establecieron
a lo largo de la sesión, qué módulos están terminados y verificados, y qué
queda pendiente.

No reemplaza al código — es el mapa para no tener que redescubrir todo esto
leyendo commit por commit.

---

## 1. Qué es esto

ERP hospitalario multi-tenant para hospitales peruanos. Cada hospital
("tenant") tiene su propia base de datos física completa; hay además una
base de datos central que guarda el catálogo de tenants, módulos
contratados, usuarios globales, roles, etc.

Todo lo que se ha construido esta sesión está **grounded en normativa real
MINSA/SUSALUD/legal peruana** — nunca se inventó un dato clínico o
regulatorio. Cuando no se tuvo certeza de un número exacto de norma, se citó
de forma conservadora o se dejó como "referencial", nunca se inventó.

## 2. Cómo está desplegado ESTE servidor (⚠️ distinto del README)

El `README.md` del repo describe un setup de desarrollo con Docker Compose
(Postgres/Redis/RabbitMQ) en el puerto 8000. **Ese no es el entorno real de
este servidor.** Este es un Windows Server con todo corriendo directo
(sin Docker para la app):

- **Backend**: FastAPI, servicio Windows via `nssm` llamado `HisErpBackend`,
  puerto **8010**. Working dir `C:\ERP_HOSPITALARIO\backend`, venv en
  `backend\venv`. Logs en `backend\service-err.log`.
- **Frontend**: Nuxt 3, servicio Windows via `nssm` llamado
  `HisErpFrontend`, puerto **3010**. Working dir
  `C:\ERP_HOSPITALARIO\frontend`. Logs en `frontend\service-err.log`.
- **Apache** hace de reverse proxy por delante de ambos.
- **PostgreSQL 15** corriendo directo en el servidor (`127.0.0.1:5432`,
  usuario `his_erp_user` / password `tech2026` — ver `.env` real para
  confirmarlo, esto es lo que se usó en esta sesión).
- **Bases de datos reales**:
  - `his_erp_db` — central (tenants, módulos, usuarios globales, roles,
    catálogo `Module`, `TenantModule`).
  - `his_hospital_reque` — Hospital Reque (el que se usó para TODA la
    verificación esta sesión).
  - `his_hospital_lima` — Hospital Lima.
  - Hospital Tumán existe como tenant pero **no tiene base de datos
    física** — siempre se omite al migrar.
  - Dato importante: la base **central también tiene todas las tablas de
    tenant** (mismo `Base.metadata`, mismas migraciones aplicadas a las
    tres bases) — están vacías/sin uso ahí, pero existen, así que un FK de
    una tabla nueva hacia `patients`, `atenciones_medicas`, etc. no rompe
    nada al migrar la central.
- Ejecutar en Docker solo se usa para la suite de tests (`docker compose
  exec ... python -m unittest tests.test_x`) — ver sección 6.

### Ciclo de despliegue usado en cada cambio (repetirlo siempre)

```
# Backend
venv/Scripts/python.exe -m py_compile <archivos tocados>
venv/Scripts/python.exe -c "import main; print('IMPORT_OK')"
# si hay tablas nuevas: escribir migración a mano, revisar `alembic heads` (debe dar UN solo head)
venv/Scripts/python.exe -m alembic upgrade head                     # central
TENANT_DATABASE_URL=postgresql+asyncpg://his_erp_user:tech2026@127.0.0.1:5432/his_hospital_reque venv/Scripts/python.exe -m alembic upgrade head
TENANT_DATABASE_URL=postgresql+asyncpg://his_erp_user:tech2026@127.0.0.1:5432/his_hospital_lima venv/Scripts/python.exe -m alembic upgrade head
nssm restart HisErpBackend
tail service-err.log   # confirmar arranque limpio, sin traceback nuevo

# Frontend
cd frontend && npm run build
# revisar el log del build filtrando ruido conocido (error-404/error-500/DEP0155 son inofensivos)
nssm restart HisErpFrontend
curl cada ruta nueva -> debe dar 200
```

### Verificación con datos reales (obligatorio, no opcional)

Cada endpoint nuevo se probó con `curl` contra `127.0.0.1:8010` usando un
JWT real generado con:

```python
from app.core.security import create_access_token
claims = {
    'sub': '<uuid de un User real>',
    'tenant_id': '55540838-24a6-4e78-843b-f9b93e57733a',  # Reque
    'name': '...', 'role': 'admin', 'panel': 'app',
    'active_modules': ['<modulo_a_probar>'],
}
print(create_access_token(claims))
```

Usuario admin real usado toda la sesión: `Lennart`,
`sub=548e3be2-eee9-47f5-b1c2-eab60801fac6`. Empleado médico de prueba real
(con colegiatura habilitada, CMP real seeded): `REQUE SIMULADO, MEDICO DE
PRUEBA`, `empleado_id=e240638f-995e-43bd-bf80-7bca417d8526`.

Cuando no existía data real de soporte (ej. ninguna orden de laboratorio
pendiente), se insertó un fixture temporal **vía ORM** (importando `main`
primero para registrar todo el metadata y que los defaults Python-side
apliquen), se ejercitó el endpoint real, y **siempre se borró después**,
re-verificando que la tabla volviera a su estado real anterior (cuidando no
tocar filas genuinamente preexistentes — ej. hay una `AtencionMedica` real
con `motivo_consulta='aaa'`, ya firmada, que aparece orgánicamente en varios
reportes; nunca se tocó).

## 3. Convenciones de código establecidas

### Estructura de un módulo hospitalario nuevo

```
backend/app/hospital/<modulo>/
  __init__.py
  models.py    # SQLAlchemy 2 declarativo, Mapped[...] 
  schemas.py   # Pydantic v2, validators con @model_validator(mode="after")
  service.py   # toda la lógica de negocio, funciones async(db, tid, user, data)
  router.py    # FastAPI endpoints finos, delegan todo a service.py
```

Registro en `backend/main.py`: import del router +
`app.include_router(router, prefix="/app/<modulo-con-guiones>", tags=[...])`.

Gate de autorización estándar en cada router:
```python
mi_user = require_any_module_jwt("mi_modulo")
...
async def endpoint(..., user=Depends(mi_user)): ...
```

### Patrón "origen dual/triple" (repetido en casi todos los módulos clínicos)

Un documento clínico nuevo casi siempre puede originarse en más de un lugar
(Consulta Externa, Emergencia, Hospitalización) o registrarse directo con
`patient_id`. Se modela con columnas FK nullable + un validator que exige
"como máximo uno" (o "exactamente uno" cuando aplica) de los orígenes:

```python
atencion_medica_id: Mapped[uuid.UUID | None] = mapped_column(..., nullable=True)
atencion_emergencia_id: Mapped[uuid.UUID | None] = mapped_column(..., nullable=True)
hospitalizacion_id: Mapped[uuid.UUID | None] = mapped_column(..., nullable=True)
patient_id: Mapped[uuid.UUID] = mapped_column(..., nullable=False)  # o nullable si se resuelve del origen
```
El `patient_id` real se resuelve del origen elegido (via `Cita.patient_id`,
`AdmisionEmergencia.patient_id`, o `Hospitalizacion.patient_id` según el
caso) — nunca se pide al usuario si ya hay un origen.

### Patrón "correlativo" (numeración atómica por tenant)

Una tabla chiquita `<Modulo>Correlativo(tenant_id, tipo, valor)` PK
compuesta, y un `INSERT ... ON CONFLICT DO UPDATE ... RETURNING valor`:

```python
async def _siguiente(db, tid, tipo, prefijo):
    stmt = insert(MiCorrelativo).values(tenant_id=tid, tipo=tipo, valor=1)
    stmt = stmt.on_conflict_do_update(index_elements=["tenant_id", "tipo"],
        set_={"valor": MiCorrelativo.valor + 1}).returning(MiCorrelativo.valor)
    n = await db.scalar(stmt)
    return f"{prefijo}-{n:08d}"
```

### Filosofía "conectar, no duplicar"

Antes de crear una tabla nueva, se buscó si el dato ya existe en otro
módulo (SIGARH, Admisión, Consulta Externa...) y se reutilizó por FK o
lectura directa. Ejemplos reales de esta sesión:
- **Informes** no persiste casi nada: son reportes en vivo sobre tablas ya
  reales de otros módulos.
- **Procedimientos** reutiliza `TiempoProcedimiento`
  (`app/sigarh/general/models.py`) como catálogo, en vez de inventar uno.
- **Servicio Social** reutiliza el campo de profesión real `TSO`
  (Trabajador Social) ya seeded en el catálogo de `Profesion`, y lee los
  campos socioeconómicos que Admisión ya captura en `Patient`
  (`marital_status`, `education_level`, `occupation`) en vez de
  duplicarlos.
- **Medicina Física** NO reutilizó `ProgramacionMedica`/`Cita` de Consulta
  Externa aunque son genéricos, porque ese router está gateado a
  `require_module_jwt("consulta_externa")` — un usuario con solo
  `medicina_fisica` activo se quedaría afuera. Se construyó un sistema de
  agenda propio con la misma forma.

### Validación de firmante/profesional (repetida en varios módulos)

Cuando un documento requiere responsabilidad legal de un profesional
(firma electrónica, certificado de defunción, notificación epidemiológica,
evaluación de trabajo social), se valida contra el catálogo REAL de
`Empleado` + `Profesion`:

```python
medico = await db.scalar(select(Empleado).where(Empleado.id==id, Empleado.tenant_id==tid, Empleado.is_active.is_(True)))
profesion = await db.scalar(select(Profesion.codigo).where(Profesion.id==medico.profesion_id, ...))
if not medico or profesion != "MED" or not medico.habilitado_colegio or not (medico.numero_cmp or medico.numero_colegiatura):
    raise HTTPException(400, "...")
```
Para trabajadores sociales el código real es `"TSO"` (confirmado que existe
en el catálogo seeded). Para médicos, `"MED"`.

### Migraciones

- Antes de escribir una migración nueva: `alembic heads` debe dar **un solo
  head**.
- Se escriben a mano (no autogenerate) cuando el cambio es dirigido —
  autogenerate contra la base central detecta drift raro porque esa base
  no se usa funcionalmente.
- Nombres de constraint planos (`fk_algo_id`, sin `op.f()`), igual que el
  resto del código ya existente.
- Se aplican SIEMPRE a las tres bases (central + Reque + Lima) en cada
  despliegue, nunca solo a una.

### Limpieza de páginas huérfanas

El scaffold original del proyecto generó para cada submódulo del nav un
trío `index.vue` / `create.vue` / `[id].vue`, casi todos con el texto
"Esta seccion estara disponible proximamente." Cada vez que se completó un
módulo real, se verificó con `grep -rln` que nadie linkeara esos
`create.vue`/`[id].vue` huérfanos y se borraron. **Quedan más por revisar**
en módulos que esta sesión no tocó todavía.

### Bugs de plataforma ya conocidos (no repetirlos)

- **`User.tenant_id` es `None`** para cuentas reales `panel='app'` en su
  propia base física de hospital (SIGARH las crea así — el aislamiento es
  por base de datos, no por columna). Cualquier query nueva contra `User`
  **no debe filtrar por `tenant_id`** si busca cuentas del panel app.
- ~~**`MEDICO_MODULOS`**~~ — **resuelto** (sesión 2026-09-16, decisión
  explícita del usuario: "eliminar el filtro hardcodeado"). Antes,
  `contexto_hospital()` intersectaba SIEMPRE `permisos` con un allowlist
  fijo en código (`MEDICO_MODULOS`/`ENFERMERIA_MODULOS` en
  `app/auth/hospital_access.py`) para `role in {'medico','enfermera'}`,
  **encima** de lo que dijera su perfil real configurado en SIGARH — un
  médico con Laboratorio habilitado en su perfil igual se quedaba sin
  acceso. Se eliminó esa intersección en tres lugares que la aplicaban de
  forma redundante:
  - `app/auth/hospital_access.py::contexto_hospital` — ya no filtra
    `permisos` contra las constantes (que se conservan solo por
    compatibilidad con los scripts históricos
    `scripts/check_perfil_medico_reque.py` y
    `scripts/migrate_perfiles_hospital.py`, que las importan).
  - `app/admin/usuarios/router.py::guardar_perfil_hospital` — ya no exige
    que `PerfilHospital.modulos` para role=medico/enfermera sea subconjunto
    de esas constantes (queda solo la validación real: subconjunto de
    `SystemRole.allowed_modules` + módulos habilitados del hospital).
  - `app/sigarh/mantenimiento/service.py` (validación de `RolSistema`) —
    misma remoción; queda solo la regla general (el módulo debe existir y
    estar habilitado para SIGARH en ese hospital).
  - Frontend: `SPerfilHospital.vue` y
    `pages/sigarh/mantenimiento/roles-sistema/{create,[id]}.vue` tenían su
    propio catálogo de checkboxes recortado a mano (`MODULOS_ROL`/
    `modulosClinicos`) que reflejaba el mismo allowlist — se quitó para
    que medico/enfermera vean el catálogo completo igual que cualquier
    otro rol/tipo_usuario.
  - **medico/enfermera ahora se gobiernan exactamente igual que cualquier
    otro rol**: su alcance real es el `SystemRole.allowed_modules`
    (Seguridad, admin panel) o el `RolSistema.modulos_permitidos` (SIGARH,
    por hospital) que el equipo configure — no hay ya un segundo control
    paralelo en código. El `SystemRole` "medico" seeded por
    `migrate_perfiles_hospital.py` sigue teniendo `allowed_modules` igual
    al viejo set (`{"consulta_externa.programacion",
    "consulta_externa.atenciones", "firma_electronica"}`) — para que un
    médico real use Laboratorio/Farmacia/etc. hace falta que un admin lo
    amplíe desde Seguridad > Roles, esto ya no requiere tocar código.
  - Verificado: `scripts/check_perfil_medico_reque.py` (regresión
    existente) sigue pasando sin cambios. Se probó además, con una
    transacción de rollback sobre `his_hospital_reque` (nunca comiteada),
    que un `PerfilHospital(role='medico', modulos=['laboratorio'])` — un
    módulo fuera del viejo set — ahora sí aparece en `active_modules`.
  - **Nota importante para SEGUIMIENTO**: `SPerfilHospital.vue` resultó
    estar **huérfano** — ningún page/component lo referencia
    (`grep -r "perfiles-hospital"` en `frontend/` solo lo encuentra a él
    mismo). El endpoint `/admin/usuarios/perfiles-hospital` (POST/PUT) y
    el modelo `PerfilHospital` parecen legado, reemplazados por el flujo
    más nuevo de `RolSistema`+`PerfilUsuario` que sí se usa desde
    `roles-sistema/*`. No se tocó más allá de corregir el mismo bug ahí
    también (por si se reactiva); decidir si se borra o se re-conecta
    queda pendiente, no evaluado a fondo esta sesión.
- **Resolución de permisos para `panel='app'`** (ver
  `app/sigarh/mantenimiento/security.py::usuario_actual` y
  `app/auth/hospital_access.py::contexto_hospital`): el JWT que manda el
  cliente casi no importa — el `active_modules` real se recalcula en cada
  request desde la base de datos: `TenantModule` (central) ∩ perfil del
  usuario (`PerfilUsuario`+`RolSistema` si tiene `perfil_usuario_id`, si no
  `PerfilHospital`). Para dar acceso real a un módulo nuevo a un usuario de
  prueba hay que tocar `TenantModule` (central), y el
  `RolSistema.modulos_permitidos` + `PerfilUsuario.modulos_acceso` del
  perfil de esa cuenta (ambos son texto JSON, no listas nativas — usar
  `json.loads`/`json.dumps`).
- **Windows Git-Bash + curl + tildes/eñes**: pasar `Ñ`, tildes u otros
  caracteres no-ASCII embebidos en un `-d "{...}"` de curl a veces produce
  `"There was an error parsing the body"` por un problema de encoding del
  propio shell, no del backend. Si pasa, reintentar el mismo payload sin
  esos caracteres confirma que es un artefacto de la terminal.
- **Fixtures via SQL crudo** (`sqlalchemy.text()`) fallan seguido por
  columnas `NOT NULL` sin `server_default` aunque el modelo tenga
  `default=` en Python. Usar siempre el ORM (`import main` primero, luego
  `db.add(Modelo(...))`) para que los defaults se apliquen.

## 4. Estado por módulo (nav de `useHospitalNav.ts`)

### Ya reales antes de esta sesión (con fixes puntuales aplicados)
Admisión, Hospitalización, Consulta Externa, Emergencia, Referencias,
Laboratorio, Imágenes, Farmacia, Caja, Fact-Config, Seguridad, General,
Auditoría.

Fixes reales encontrados y corregidos en estos módulos durante la sesión
(no solo features nuevas):
- **Farmacia**: `create_movement()` marcaba `estado="PAGADA"` en toda venta
  sin que existiera un pago real en Caja — corregido para calcular el
  estado desde `CobroItem` reales.
- **Seguridad**: bug de `User.tenant_id` (ver arriba).
- **AtencionEmergencia**: no tenía `firmado_por_id` ni validación de
  identidad del firmante (a diferencia de `AtencionMedica`, que sí la
  tenía) — se agregó columna + validación + evidencia con hash SHA-256,
  igual de rigurosa que Consulta Externa.
- Dashboard general (`DashboardGeneral.vue`) reemplazó el grid genérico de
  tarjetas por indicadores reales en vivo por módulo activo.
- Sidebar: scroll interno oculto (antes crecía la página entera), acordeón
  con auto-scroll al grupo activo.

### Construidos desde cero esta sesión (backend + frontend + migración +
tests + verificados contra producción real, y limpiados después)

| Módulo | Tablas nuevas | Qué hace |
|---|---|---|
| **Archivo Clínico** (2 submódulos que faltaban) | 0 | Conecta HC Electrónica y Personal de Archivo a datos ya reales |
| **SIS** | `SisCorrelativo`, `FormatoFua` | Formato Único de Atención (RM 573-2021-MINSA), reutiliza `Seguro.requiere_fua` |
| **HIS** | `HisEnvios` | Reporte estadístico HIS-MINSA Anexo 4B, formato-his.csv, envíos a la MicroRed |
| **Informes** | 0 (puro reporte) | Reporte por Médico, Reportes Hospitalización, Gestión Cupos, Gestión Tickets, Visor Colas, Externos |
| **TeleSalud** | `TelesaludSolicitud` | Bandeja de solicitud de teleconsulta, enlaza a `Cita` con `modalidad='VIRTUAL'` |
| **Banco de Sangre** | 7 tablas (Donante, UnidadSangre, ComponenteSanguineo, SolicitudTransfusional, etc.) | PRONAHEBAS/Ley 26454. Tamizaje serológico, compatibilidad ABO/Rh real, trazabilidad completa |
| **Hemodiálisis** | `PacienteHemodialisis`, `SesionHemodialisis` | Programa crónico, ultrafiltración auto-calculada |
| **Medicina Física** | 4 tablas (Programa, TecnologoPrograma, ProgramacionMF, SesionMF) | Agenda propia (no reutiliza Consulta Externa por el gate de JWT), reprogramación en bloque, bloqueo de horario |
| **Firma Electrónica** | `FirmaElectronicaRegistro` | Bandeja de firma pendiente + trazabilidad, reutiliza la lógica real de firma de Consulta Externa/Emergencia |
| **Salud Ambiental** (Defunciones) | `CertificadoDefuncion` | Certificado con cadena causal CIE-10 (A/B/C/D), SINADEF/RENIEC (seguimiento honesto, sin integración real) |
| **Epidemiología** | `FichaEpidemiologica` | 5 fichas (Covid/Cáncer/Diabetes/Dengue/Leptospirosis) en una tabla, `datos_clinicos` JSON validado por schema Pydantic específico por tipo. RENACE/CDC-MINSA |
| **Servicio Social** | `EvaluacionSocial`, `GestionSocial` | Caso social abierto con seguimiento en el tiempo. Ley 23808. Deriva a MIMP/CEM/INABIF/DEMUNA |
| **Procedimientos** | `ProcedimientoAsignacion`, `AtencionProcedimiento` | Reutiliza `TiempoProcedimiento` de SIGARH. Exige consentimiento informado (Ley 26842 art. 4) antes de "realizar" |

Cada uno de estos tiene su `tests/test_<modulo>.py` (compile-verificado con
`py_compile`, pensado para correr en Docker — ver sección 6; no se
ejecutaron realmente en esta sesión bare-metal).

### Pendientes

- ~~**Facturación**~~ / ~~**Seguimiento**~~ — **resuelto** (commit
  `6da39b4`, sesión 2026-09-16). `app/hospital/caja/router.py` agregó
  `cuentas_user = require_any_module_jwt("caja", "facturacion")` aplicado
  solo a `GET /cuentas/buscar` y `GET /cuentas/{numero_cuenta}` (el resto
  de Caja — sesiones, cobros, comprobantes — sigue exigiendo únicamente
  `"caja"`). `app/hospital/hospitalizacion/router.py` agregó
  `seguimiento_user = require_any_module_jwt("hospitalizacion",
  "seguimiento")` aplicado solo a `GET /hospitalizaciones`,
  `GET /hospitalizaciones/{id}` y `GET|POST
  /hospitalizaciones/{id}/notas` (admisión, altas, interconsultas,
  consentimientos y censo siguen exigiendo únicamente
  `"hospitalizacion"`). Se optó por gate por-endpoint en vez de abrir el
  router entero, para no darle a un tenant con solo `"facturacion"` o
  `"seguimiento"` acceso a operaciones que no le corresponden (abrir caja,
  cobrar, dar de alta, etc.). Verificado con JWT real (`sub` de Lennart,
  `role='administrador'`) contra `127.0.0.1:8010`: ambos endpoints
  responden 200 sin regresión. **Ojo**: no se pudo probar en vivo el caso
  negativo (una cuenta *solo* con `"facturacion"`/`"seguimiento"`, sin
  `"caja"`/`"hospitalizacion"`) porque Lennart es `role='administrador'`
  sin perfil asignado, y `contexto_hospital()` le da automáticamente
  *todos* los módulos habilitados del tenant (`permisos = set(habilitados)
  if not perfil`) — para aislar ese caso haría falta un
  `PerfilHospital`/`PerfilUsuario` de prueba con exactamente un módulo. La
  lógica de `require_any_module_jwt` (intenta cada código, OR) se confirmó
  por lectura de código en `app/tenants/entitlements.py:107-135` y es el
  mismo patrón ya usado en producción para otros módulos compartidos.
- Páginas bajo `pages/app/caja/cuentas/` y
  `pages/app/hospitalizacion/seguimiento-paciente/` — **confirmado que no
  son huérfanas**: las tres (`index`/`create`/`[id]`) de cada carpeta ya
  están completas y funcionales (no tienen el texto placeholder
  "próximamente"). `create.vue` redirige a la vista real en ambos casos
  (no hay concepto de "crear" en Cuentas ni en Seguimiento — este último
  se registra dentro de una hospitalización ya admitida), e `[id].vue`
  abre el detalle real vía deep-link. No requieren limpieza.

## 5. Cambios commiteados en la sesión 2026-09-16

Los 5 archivos que en el handoff anterior estaban "sin commitear" se
verificaron (diff revisado, build de frontend limpio, ambos servicios
reiniciados, todas las rutas devuelven 200) y se commitearon junto con el
fix de Facturación/Seguimiento de arriba, en `6da39b4`:
- `frontend/components/BancoSangrePanel.vue` — cambia el input de "pegar
  ID de componente" por un `<select>` con los componentes disponibles del
  tipo correcto (mejor UX).
- `frontend/pages/app/admision/agendamiento/create.vue` — el stub
  "próximamente" ahora redirige a la página real.
- `frontend/pages/app/hospitalizacion/panel-camas/{index,create,[id]}.vue`
  — soporta abrir el detalle de una cama por query param (deep-link).
- `backend/app/hospital/caja/router.py`,
  `backend/app/hospital/hospitalizacion/router.py` — fix de Facturación/
  Seguimiento descrito arriba.

**Corrección de un dato de este mismo handoff**: el `sub` de Lennart
(`548e3be2-eee9-47f5-b1c2-eab60801fac6`) es correcto — durante la
verificación se llegó a dudar de él porque una consulta preliminar contra
`AsyncSessionLocal` sin pasar por `get_tenant_sessionmaker` cae en la BD
**central** (`his_erp_db`), no en `his_hospital_reque` (el
`TENANT_DATABASE_URL` de entorno solo lo usa Alembic, la app en caliente
siempre resuelve la BD del tenant vía `Tenant.database_name`). La central
tiene su propia fila coincidente en nombre pero con otro UUID — no tocar
esa tabla pensando que es la de Reque.

## 6. Cómo correr los tests

**Actualizado 2026-09-16: ya se corrieron de verdad, por primera vez.**
Docker **no está instalado en este servidor** (ni en Bash ni en
PowerShell) — pero no hace falta: los tests solo necesitan Postgres real,
que ya corre bare-metal aquí. Se corren directo con el venv:
```
cd backend
RUN_ARCHIVO_DB_TESTS=1 venv/Scripts/python.exe -m unittest discover -s tests -v
```
(un solo archivo: agregar `-p test_<modulo>.py`). Todos extienden
`test_archivo_clinico.ArchivoClinicoTests`, que crea un
`Tenant`/`User`/`Patient`/`ClinicalRecord` de prueba dentro de una
transacción con rollback automático por caso — nunca tocan Reque/Lima/central
reales, es 100% seguro re-correrlos.

**Se encontraron y corrigieron dos bugs reales en el arnés compartido**
(`ArchivoClinicoTests`, commit `782c4b5`) que hacían que el 100% de los
130 tests fallara SIN LLEGAR NUNCA a ejercitar la lógica de negocio real
de ningún módulo — es decir, esta suite nunca había pasado, ni siquiera
una vez, desde que se escribió:
1. El fixture base nunca seteaba `Tenant.database_name`, nunca creaba un
   `User` real, y no redirigía `get_tenant_sessionmaker()` hacia la misma
   transacción de prueba — los tres requisitos que
   `usuario_actual()` necesita para resolver una cuenta `panel='app'`.
   Sin esto, **todo** test daba 401 "Hospital no encontrado o inactivo"
   de entrada.
2. Una vez resuelto lo anterior, quedó expuesto un segundo bug, más
   profundo: `get_db`, `get_db_central` y la sesión de tenant abrían
   cada uno su propia `AsyncSession` sobre la misma conexión/transacción
   externa, y FastAPI no las cerraba necesariamente en el mismo orden en
   que las abrió → se rompía el apilamiento LIFO de savepoints de
   Postgres (`InvalidSavepointSpecificationError`). Se agregó
   `_SharedTestSession`, que cuenta referencias para que las tres
   compartan una sola sesión real por solicitud HTTP.

**Estado actual tras el fix: 52/130 tests pasan de verdad** (antes: 0,
sin excepción). Completamente verdes: `test_archivo_clinico` (8/8),
`test_auditoria` (5/5), `test_general_app` (4/4), `test_hemodialisis`
(5/5), `test_imagenologia` (6/6), `test_medicina_fisica` (6/6). Parciales:
`test_laboratorio` (8/9), `test_hospitalizacion` (4/6), `test_referencias`
(5/6), `test_seguridad` (1/4).

**Actualizado 2026-09-21: 133/133 tests pasan de verdad.** Se arreglaron
los 13 archivos pendientes más `test_hospitalizacion`, `test_referencias`,
`test_seguridad` y `test_laboratorio` (que ya tenían fallas parciales
previas, de otra causa). Hallazgos reales, no solo mecánicos:

- **Causa raíz #1 (la ya identificada)**: falta de `flush()` granular.
  Confirmado y corregido en los 13 archivos — hace falta un `await
  db.flush()` después de *cada* `db.add()` cuyo id se referencia en un
  objeto agregado más adelante dentro del mismo bloque `async with
  self.session()`. Un solo `flush()`/`commit()` al final del bloque NO
  basta ni siquiera agrupando por "nivel de dependencia": el orden de
  INSERT que emite SQLAlchemy dentro de un mismo flush no se puede asumir
  topológico cuando las FKs se asignan como UUID crudo (sin `relationship()`
  de por medio) — hay que forzar el orden a mano con flushes intermedios.
- **Causa raíz #2 (nueva)**: varios fixtures ponían `empleado_id` en los
  claims del JWT de prueba, pero `contexto_hospital()`
  (`app/auth/hospital_access.py`) SIEMPRE re-resuelve `empleado_id` desde
  la columna real `User.empleado_id` en BD, ignorando el claim — sin un
  `UPDATE users SET empleado_id=...` real el endpoint respondía 422 "la
  cuenta debe estar vinculada a un empleado" (`test_caja`,
  `test_hospitalizacion`). Mismo mecanismo para pruebas de aislamiento
  multi-tenant: si el `User.empleado_id` de prueba apunta a un `Empleado`
  del tenant A, una request con JWT de tenant B devuelve 403 "empleado de
  otro hospital" en vez de 404 — hay que limpiar `empleado_id` a `NULL`
  al simular el cambio de tenant.
- **Causa raíz #3**: roles inventados en fixtures (`"admision"`,
  `"enfermeria"`) que no existen en el catálogo real de `SystemRole`
  (panel='app'): `administrador, enfermera, farmaceutico, laboratorista,
  cajero, tuasis, medico`. `validar_rol_hospital()` los rechaza con 403
  "rol hospitalario inactivo o no existe". Corregido usando roles reales
  (`test_admision_extra`).
- **Causa raíz #4**: columnas NOT NULL genuinamente omitidas en el
  fixture (`Medicamento.nombre_generico`, `CajaSesion.registrado_por`) y
  FKs a catálogos que no existían (`Profesion.grupo_ocupacional_id`
  apuntando a un UUID inventado en vez de crear el `GrupoOcupacional`
  real primero) — `test_farmacia`, `test_laboratorio`,
  `test_epidemiologia`, `test_salud_ambiental`, `test_servicio_social`,
  `test_firma_electronica`.
- **Bug real corregido en producción** (no solo en tests):
  `app/hospital/his/service.py::list_atenciones_his` no tenía `ORDER BY`
  en las dos queries que arman el reporte HIS-MINSA — con dos atenciones
  firmadas en el mismo microsegundo (posible en Windows por resolución de
  reloj), el orden de las filas devueltas por Postgres no era
  determinista, así que el mismo reporte podía salir en distinto orden en
  dos corridas idénticas. Se agregó `.order_by(firmado_at, id)` a ambas
  queries — deploy verificado (`py_compile` + `import main` + restart de
  `HisErpBackend` sin traceback + `curl` con JWT real de Lennart contra
  `/app/his/formato-his` en Reque, 200 con datos reales).
- **Bugs de test genuinamente mal escritos** (no del código real),
  corregidos para reflejar el comportamiento real y correcto observado:
  `test_caja` esperaba formato Decimal con 4 decimales fijos en campos
  que en realidad vienen de `Tarifario.precio` (columna `Float`, no
  `Numeric`) y por eso no traen ceros de relleno; `test_referencias`
  probaba un caso "duplicado" con un payload incompleto que en realidad
  dispara 422 de validación antes de llegar al 409 de negocio;
  `test_seguridad` asumía un total absoluto de cuentas `panel='app'`
  ignorando que esa consulta es deliberadamente global (sin filtro por
  tenant — el aislamiento real es por BD física, ver docstring del
  archivo) y que la BD central de este servidor ya tiene datos reales
  preexistentes (la cuenta real "Lennart Sosa") — se cambió a medir un
  baseline en caliente y comparar por delta, en vez de un número fijo
  inventado.

Todos los detalles y el patrón exacto de flush a aplicar quedan en los
commits de esta sesión — revisar el diff de `backend/tests/*.py` y
`backend/app/hospital/his/service.py` si hace falta repetir el patrón en
un archivo de test nuevo.

## 7. Reglas que el usuario pidió mantener siempre

- Nunca inventar datos clínicos o normativos — fundamentar en MINSA/SUSALUD
  reales ya presentes en el código o genuinamente conocidos; si hay duda
  sobre un número exacto de norma, citar de forma conservadora.
- Conectar con datos/tablas ya reales de SIGARH u otros módulos en vez de
  duplicar CRUD.
- Todo cambio se despliega a producción real (las tres bases, reinicio de
  ambos servicios) — no queda nada "solo en el código".
- Verificar cada feature nueva con curl + JWT real contra
  `127.0.0.1:8010`, limpiando cualquier dato de prueba insertado después.
- Corregir bugs reales encontrados en el camino, no solo construir lo
  pedido.
- Seguir el nav en orden, módulo por módulo, confirmando con el usuario
  antes de saltar a los que él mismo pidió dejar para el final.

## 8. Auditoría de integridad end-to-end del lado hospitalario (en curso, sesión 2026-09-16)

El usuario pidió verificar que **todos** los módulos del panel `app`
(hospitalario) funcionen de punta a punta, se conecten bien con SIGARH, y
no tengan campos/flujos inventados — corrigiendo cada hallazgo real en el
momento en vez de solo anotarlo. Metodología: barrido estructural primero
(stubs, TODOs, routers huérfanos), después revisión profunda módulo por
módulo del nav siguiendo el orden de la sección 4, comentando avances y
arreglando en el momento.

### Barrido estructural (resultado: limpio)
- Cero páginas con texto "próximamente" en todo `pages/app/`.
- Los 25 módulos del nav tienen su router registrado en `main.py` y su
  carpeta de páginas completa.
- Cero marcadores de código incompleto (TODO/FIXME/mock/placeholder/dummy)
  en backend ni frontend del lado hospitalario.

### Bloque 1 — Admisión, Hospitalización, Consulta Externa, Emergencia (revisado)

**Hallazgo 1 (corregido)**: los items de nav "Citados", "Agendamiento" y
"Programación Médica" **dentro de Admisión** llaman directo a 17
endpoints de `/app/consulta-externa/*` (citas completo, programación
médica completo, catálogos de servicios/especialidades/médicos/seguros)
que estaban gateados **solo** a `"consulta_externa"`. Un hospital con
Admisión pero sin Consulta Externa habría recibido 403 en esos 3 links.
Corregido con el mismo patrón de gate por-endpoint que Facturación/
Seguimiento: `agenda_user = require_any_module_jwt("consulta_externa",
"admision")` en `app/hospital/consulta_externa/router.py`, aplicado solo
a esos 17 endpoints (citas, programacion-medica y sus catálogos). Lo
clínico (triaje, atenciones médicas, órdenes de lab/imagen/farmacia,
interconsultas, referencias, bandeja electrónica — 37 endpoints) sigue
exclusivo de `"consulta_externa"`.

**Hallazgo 2 (corregido)**: la página "Admisión de emergencia → Crear"
busca (`GET /app/admision/dni/{dni}`) y registra (`POST /app/admision/`)
pacientes contra endpoints gateados **solo** a `"admision"`. Un hospital
con Emergencia pero sin Admisión no podría registrar a alguien que llega
por la puerta de emergencia — el caso más delicado porque Emergencia
suele ser primera línea. Corregido igual: `paciente_o_emergencia_user =
require_any_module_jwt("admision", "emergencia")` en
`app/hospital/admision/router.py`, aplicado solo a esos 2 endpoints (el
resto de Admisión — altas, lista de espera, anuncios, mensajito, mover
historia clínica — sigue exclusivo de `"admision"`).

Mitigante en ambos casos: revisando `app/admin/seeder_niveles.py`,
**ningún nivel de hospital seedeado separa hoy estos módulos** (Admisión
+ Consulta Externa siempre van juntos; Emergencia siempre viene con
Admisión), así que no se manifestaba en producción real — pero es la
misma clase de brecha arquitectónica que Facturación/Seguimiento, latente
para el día que alguien desactive un módulo individualmente desde
Seguridad. Verificado con JWT real contra `127.0.0.1:8010`: los 17+2
endpoints ampliados siguen en 200/404 según corresponda, y un endpoint
clínico de control (`triaje/pendientes`) sigue en 200 sin regresión.

**Resto de bloque 1, sin hallazgos**:
- DNI lookup de Admisión (`app/shared/dni.py`) llama a un servicio
  externo real y configurable — nunca inventa datos, degrada a `None` si
  no hay API key.
- Firma electrónica de Consulta Externa: hash SHA-256 + validación real
  de médico/CMP/colegiatura.
- Referencias cita la norma real NTS N° 018-MINSA/DGSP-V.01.
- Hospitalización ya cubierto por el fix de Facturación/Seguimiento de
  esta misma sesión.

### Bloques pendientes de revisar (orden acordado)
2. Referencias, Laboratorio, Imágenes, Farmacia, Caja
3. Archivo Clínico, SIS, HIS, Informes, TeleSalud
4. Servicio Social, Epidemiología (✅ ya revisado, sin hallazgos — cita
   RENACE/CDC-MINSA real con nota honesta de "sin integración real"),
   Banco de Sangre, Hemodiálisis, Medicina Física, Firma Electrónica,
   Salud Ambiental, Procedimientos
5. Fact-Config, Seguridad, General, Auditoría

### Hallazgo menor sin corregir (a decidir con el usuario, no es un bug de acceso)
- **Farmacia / DIGEMID**: el item de nav "DIGEMID" no tiene reporte
  propio — en `service.py` es literalmente un alias de "Saldos"/"Saldo
  Almacén" (`if kind in {"saldos","saldo-almacen","digemid"}: return
  await list_stock(...)`). Los datos que trae sí son reales y relevantes
  (registro sanitario, controlado, cadena de frío, vencimiento), pero no
  arma el formato de reporte oficial SISMED-DIGEMID — es la misma vista
  que Saldos con otro nombre en el menú. No es un dato inventado, solo un
  ítem de nav que promete más de lo que entrega hoy.

## 9. Fusión con el trabajo de otro dev en `origin/main` (sesión 2026-09-16)

Mientras esta sesión trabajaba, otro desarrollador subió 13 commits propios
a `origin/main`, divergentes de los 13 commits locales de esta sesión desde
el mismo punto común (`38bc46e`). El usuario pidió fusionar todo con
cuidado. Resultado: **fusionado y desplegado** (commit de merge `ee36644`,
push real a `origin/main`).

### Qué trajo el otro dev (a grandes rasgos)
- **`app/core/audit.py`**: sistema de **auditoría automática** vía
  listener de SQLAlchemy (`before_flush`/`after_flush`) que audita
  CUALQUIER insert/update/delete de CUALQUIER modelo, en cualquier sesión
  (central o física de un hospital), sin necesidad de llamadas manuales.
  Reemplaza (y vuelve redundantes) los `create_audit_log()`/`audit()`
  manuales que existían sueltos en varios módulos.
- `is_superadmin` y `session_version` en `User` (protección de la cuenta
  fundacional, revocación de sesión al cambiar contraseña/rol/perfil).
- Módulo de notificaciones admin (`app/admin/notificaciones/`), perfil de
  cuenta admin (`app/admin/perfil/`), `app/core/concurrency.py`
  (`gather_limitado`, fetch paralelo por hospital), `backend/workers/`
  (Celery, sin usar todavía en este servidor).
- Refactor amplio de estilos SIGARH: `sigarh-table.css` y
  `sigarh-wizard.css` compartidos, aplicados a Admin (hospitales, módulos,
  niveles hospitalarios, auditoría, reportes) y a varias páginas CRUD de
  SIGARH (cajas, seguros, tarifario, paquetes, tiempos, examenes,
  nutrición, profesiones).

### Conflictos reales resueltos (no solo mecánicos)
- **`auth/models.py`**: aditivo (cada lado agregó columnas distintas al
  mismo modelo `User`) — sin pérdida.
- **`sigarh/mantenimiento/security.py`**: se combinó la resolución de
  permisos de `panel='app'` (necesaria para el fix de `MEDICO_MODULOS` de
  esta sesión) con la nueva revocación de sesión por `session_version`.
- **`sigarh/mantenimiento/service.py`**: se mantuvo el soporte de
  `PerfilUsuario` para `panel='app'` (rol.panel in {"sigarh","app"}, con
  el argumento `rol.panel` a `modulos_habilitados`) + la nueva validación
  defensiva de `RolSistema` nulo. **Importante**: se retiraron `auditar()`
  y `snapshot()` (y sus 3 puntos de llamada) que casi se restauran por
  error — ver más abajo.
- **`admin/usuarios/service.py` y `router.py`**: se adoptó la versión más
  nueva (fetch paralelo por hospital vía `_usuarios_de`/`gather_limitado`,
  protecciones `is_superadmin`/último administrador, patrón
  `_cuenta_localizada` como context manager). Se retiraron las
  restauraciones manuales de `create_audit_log` en `create_user`/
  `update_user`/`toggle_user`/`delete_user` por la misma razón.
- **`tests/unit/test_sigarh_usuario_update.py`**: los dos lados tenían
  aserciones CONTRADICTORIAS (¿puede `perfil_id` limpiarse a `null` en un
  PATCH, o no?). Se verificó contra el schema real (`esquema_parcial` en
  `mantenimiento/schemas.py` relaja explícitamente los campos `*_id` a
  nullable) y se confirmó que el comportamiento vigente es "sí se puede
  limpiar" — se tomaron las pruebas del otro dev.
- **27 archivos `.vue`**: 24 eran el mismo conflicto trivial
  (`const {api: $api}` vs `const {api}`, sin uso real de `$api` en el
  resto del archivo — se tomó `api`). Los otros 3
  (`seguros/[id].vue`, `seguros/create.vue`, `seguros/index.vue`) tenían
  la versión del otro dev más completa (template + script correctamente
  emparejados); se tomó esa, combinando en un caso el `title` de la
  página con el `middleware: ['auth']` que el otro dev había agregado.

### Un hallazgo real que casi se restaura por error
Al ver que `create_audit_log()`/`auditar()`/`audit()` "faltaban" en varios
archivos sin marca de conflicto, la primera hipótesis fue que el merge los
había descartado por accidente y se empezaron a restaurar manualmente.
Investigando más (el comentario de `laboratorio/service.py` menciona
literalmente "auditoria automatica (before_flush)") se confirmó que es
**limpieza deliberada** del otro dev al migrar a `app/core/audit.py`. Se
revirtieron todas esas restauraciones. Sí se corrigió un caso real de
código roto: `sigarh/mantenimiento/router.py` todavía llamaba a
`svc.auditar(..., 'hospital_user_disabled')`, una función que ya no
existía en `service.py` — eso habría lanzado `AttributeError` en
producción la primera vez que alguien deshabilitara una cuenta SIGARH
hospitalaria. Se quitó esa llamada (la mutación `is_active=False` +
`commit()` ya queda auditada automáticamente).

### Migraciones
Alembic tenía 2 heads divergentes (uno por rama). Se resolvió con
`alembic merge` (commit `e4f3bfacf4f5`, sin cambios de schema propios) y
se aplicó `alembic upgrade head` a las 3 bases reales (central, Reque,
Lima) antes de reiniciar los servicios.

### Duplicado de auditoría — resuelto (commit `4806c31`)
Los módulos construidos en sesiones anteriores (admision_extra,
banco_sangre, caja, epidemiologia, farmacia, hemodialisis, his,
hospitalizacion, imagenes, medicina_fisica, procedimientos, referencias,
salud_ambiental, servicio_social, sis, telesalud — 16 en total) tenían su
propia función local `audit(db, tid, user, model, obj_id, action, before,
after)` llamada a mano (~90 puntos de llamada). Con `app/core/audit.py`
ya activo, esas acciones se auditaban dos veces. Se quitó la función local
y todas sus llamadas (script con `ast` para ubicarlas con precisión —
varias estaban envueltas en múltiples líneas), más las variables
`before`/`cambios` que quedaron sin uso y los imports que dejaron de
hacer falta (detectado y aplicado con `ruff --select F401,F841 --fix
--unsafe-fixes`).

De paso se corrigió un bug real independiente en
`app/hospital/imagenes/service.py::audits()`: consultaba `AuditLog` (tabla
solo central) contra la sesión física del hospital — nunca iba a
encontrar los registros reales. Se cambió a `AsyncSessionLocal` (central),
igual que ya estaba corregido en `laboratorio/service.py`.

Verificado: `tests.test_imagenologia` volvió a 6/6 (la aserción de conteo
de auditoría que había detectado el duplicado, 8→4, vuelve a pasar).
Suite completa: 52/130 (igual que antes de la fusión). Backend reiniciado
sin traceback, verificado con JWT real (banco-sangre, hemodialisis,
servicio-social, his, admisión → 200/422 esperado, cero 500).

### Verificación final de toda la sesión de fusión
`alembic heads` → un solo head. Backend compila e importa completo.
Frontend compila (`npm run build`, sin errores nuevos). Ambos servicios
reiniciados sin traceback en cada despliegue. Suite de tests: 52/130 pasan
de verdad (los 78 restantes son el problema de orden de FK en fixtures de
la sección 6, preexistente y sin relación con la fusión ni con el fix de
auditoría — no es una regresión funcional de la app real). Push real a
`origin/main` hecho en dos commits: `cb2e08c..ee36644` (la fusión) y
`ee36644..4806c31` (el fix de auditoría duplicada).

### Segunda fusión (misma sesión, después del tema de pacientes/tema verde)
El otro dev volvió a subir cambios (139 archivos: aprovisionamiento de
hospitales endurecido, `AuditLog` con fallback, `admin/busqueda`, varias
paginas de Admin/SIGARH). Esta vez **cero superposición de archivos** con
lo que esta sesión tocó (confirmado con `git diff --name-only <base>
origin/main` antes de fusionar) — `git merge origin/main` resolvió solo,
sin conflictos. Igual apareció otro par de heads divergentes de Alembic
(cada rama había agregado migraciones propias); se resolvió igual, con
`alembic merge` (`8fabfac480de`), aplicado a las 3 bases reales.

**Descuido propio, encontrado y corregido en el momento**: la migración
de merge de la fusión ANTERIOR (`e4f3bfacf4f5`) se había generado y
aplicado a las 3 bases en su momento, pero nunca se le hizo `git add` —
quedó solo en disco. Cuando la migración de ESTA fusión
(`8fabfac480de`) la referenció como padre (`down_revision`) y se
empujó a `origin/main`, el historial de Alembic en el repo remoto quedó
apuntando a un archivo que no existía ahí — cualquiera que clonara desde
cero y corriera `alembic upgrade head` se habría encontrado con
"can't locate revision e4f3bfacf4f5". Se detectó revisando `git status`
después del push (el archivo seguía apareciendo como `??` sin explicación
clara) y se corrigió con un commit aparte (`eaba2f1`) agregando ambos
archivos de migración de merge que faltaban. Lección para la próxima:
después de `alembic merge`, comprobar explícitamente `git status` antes
de dar por commiteado un despliegue con migraciones — no asumir que
"ya se corrió" significa "ya quedó en git".

Verificado igual que la fusión anterior: compila, importa, 3 bases
migradas, ambos servicios reiniciados sin traceback, suite de tests en
52/130 (mismo baseline, sin regresión). Push final a `origin/main`:
`f7a03be` (la fusión) y `eaba2f1` (el fix de las migraciones faltantes).

### Tercera fusión (sesión 2026-09-21) — MFA obligatorio + cookies httpOnly
El otro dev subió 1 commit (`9ea9570`): MFA (TOTP) obligatorio para el panel
admin, sesión migrada de localStorage/Authorization header a cookies
httpOnly por panel (`access_token_admin`/`access_token_app`/
`access_token_sigarh`), CSRF, rate limiting de login y tracking de refresh
tokens. Tocaba justo los mismos 3 archivos de login (`pages/login.vue`,
`pages/app/login.vue`, `pages/sigarh/login.vue`) y `stores/auth.store.ts`
que esta sesión había tocado hoy mismo (toast de bienvenida post-login).

**Procedimiento seguido** (mismo patrón que las fusiones anteriores,
adaptado a que esta vez había trabajo local sin commitear en vez de
commits locales):
1. `git stash push -u` — guarda todo el trabajo de diseño en curso
   (dashboard/sidebar/Panel de Camas/Citados/Pacientes + los fixtures de
   tests arreglados) sin commitear nada prematuramente.
2. `git merge origin/main` — fast-forward limpio, sin conflictos de
   historial (el local no tenía commits propios, solo working tree sucio).
3. `git stash pop` — acá sí apareció el único conflicto real, en
   `pages/login.vue` (función `signIn`): el otro dev agregó la rama MFA
   (`response.mfa_required`), esta sesión había agregado el toast. Se
   resolvió moviendo el toast a `finalizarLogin()` (la función que
   **ambos** caminos —login directo sin MFA, y login-luego-verificar-MFA—
   llaman al terminar de verdad), en vez de dejarlo en `signIn()` donde
   dispararía antes de tiempo si al usuario le faltaba el segundo factor.
   `app/login.vue` y `sigarh/login.vue` fusionaron solos (sin conflicto):
   el otro dev quitó el guardado manual de `access_token`/`refresh_token`
   en el store (ahora llegan como cookie httpOnly), el toast de esta sesión
   quedó intacto en la misma función.
4. Dependencias nuevas del backend (`pyotp`, `qrcode` — generación/
   verificación TOTP y QR) instaladas en el venv real.
5. 2 migraciones nuevas (`b0fbaf767c28_mfa_totp_en_users`,
   `c1a2b3d4e5f6_cifrar_mfa_secret`) aplicadas a las 3 bases reales.
6. Confirmado por lectura de código (`app/core/dependencies.py`) que el
   `Authorization: Bearer` sigue aceptado como fallback además de la
   cookie httpOnly — los scripts de verificación con JWT manual que usa
   esta sesión (`create_access_token()` + curl) siguen funcionando sin
   cambios.

Verificado: `alembic heads` un solo head, backend compila e importa,
frontend compila sin errores nuevos, ambos servicios reiniciados sin
traceback, **suite de tests completa: 136/136 pasan** (subió de 133 por
los tests nuevos que trajo el otro dev — `test_crypto`, `test_totp_replay`,
`test_rate_limit_login`, `test_refresh_tracking`,
`test_dashboard_usuarios_hospital`, `test_reportes_mensuales_filtro_tenant`
— todos verdes, sin regresión de ningún lado). Verificado además con curl
+ JWT real contra Reque (`/app/consulta-externa/citas`,
`/app/admision/buscar`) → 200 en ambos, confirmando que el merge no rompió
las páginas trabajadas hoy.

**Sin commitear/pushear todavía**: el trabajo de diseño de esta sesión
(dashboard, sidebar, Panel de Camas, Citados, Pacientes, tema global
`hospital-theme.css`, fixtures de tests) sigue solo en el working tree
local, ya reconciliado con el merge pero no subido a `origin/main` —
pendiente de que el usuario confirme antes de hacer push, para no pisar
al otro dev si sigue trabajando en paralelo.

## 10. Simulación del flujo Consulta Externa → Imágenes en Reque (sesión 2026-09-24)

Pedido: simular que 3 pacientes reales de Reque tuvieron cita el
**25/09/2026 (06:00–09:00)**, pasaron triaje y atención médica, y el médico
pidió estudios de imagen. La orden (`OrdenImagen`) es el punto de integración
previsto con **PaxeraHealth**; por decisión del usuario **no hay integración
real** (ni HL7 ni DICOM Worklist): solo se simulan los datos.

### Código
- **Nuevo tipo de cuenta hospitalaria `imagenologo`**: `sigarh/mantenimiento/schemas.py`
  (`tipo_usuario` Literal), `admin/usuarios/schemas.py` (`ROLES_VALIDOS`),
  `scripts/migrate_perfiles_hospital.py`, selects de
  `pages/sigarh/mantenimiento/roles-sistema/{create,[id]}.vue` y
  `pages/admin/usuarios/{create,[id],index}.vue`, `composables/useRoleLabel.ts`.
  `SystemRole` central `imagenologo` (panel app, `allowed_modules=null`, igual
  que laboratorista) creado en `his_erp_db`. Sin validación de profesión (igual
  que laboratorista); en `/app` cae en `DashboardGeneral`.
- **Bug corregido, SIGARH > Imagenología > Exámenes**: el formulario mandaba
  `region_anatomica`/`tiempo_resultado`/`descripcion`, campos que el modelo no
  tiene. Pydantic los descartaba en silencio, así que la región nunca se guardaba
  y el listado mostraba siempre "—". Ahora usa `parte_cuerpo` y `duracion_min`
  (min). Se quitó "Descripción" (no tiene columna) y el "Código" duplicado de `[id].vue`.
- **Historial de atenciones** (`AtencionMedicaListItem` + `list_atenciones_medicas`
  + `historial.vue`): ahora expone y muestra `prestaciones` como badge (p. ej.
  "Imágenes") junto al destino. Antes el médico no veía en el listado que había
  pedido imágenes. Nota: `firmar_atencion_medica` solo admite destino
  ALTA/HOSPITALIZACION/REFERENCIA; "Imágenes" es una *prestación*, no un destino.

### Datos (script idempotente `backend/scripts/seed_flujo_imagenes_reque.py`)
Todo pasa por las funciones reales de servicio (`create_programacion`,
`create_cita`, `confirmar_cita`, `create_triaje`, `create_atencion_medica`,
`create_orden_imagen`, `firmar_atencion_medica`, `hospital_users.guardar`).
- Catálogo `sigarh_examenes_imagenologia` de Reque (estaba vacío): RADIOGRAFÍA DE
  TÓRAX, TOMOGRAFÍA DE CRÁNEO y RESONANCIA MAGNÉTICA DE CEREBRO. **Sin código
  CPMS y con precio 0**: se completan en SIGARH, no se inventaron.
- Empleados de prueba: `PRUEBA IMAGENES, MEDICO SOLICITANTE` (MED, CMP
  `QA-CMP-IMG`, DNI 00009981) y `PRUEBA REQUE, TECNOLOGO IMAGENES` (TME,
  `QA-CTMP-IMG`, DNI 00009982).
- RolSistema/PerfilUsuario `IMAGENOLOGIA` (panel app, módulos `["imagenes"]`).
- Cuentas `medico.imagenes.qa` (perfil "Médico de consulta externa", con PIN de
  firma) e `imagenologo.qa`. Las contraseñas se imprimieron una sola vez al usuario.
- Programación 25/09 06:00–09:00 (Medicina / Medicina Interna, 20 min) y citas
  06:00 Cruz Aguilar Elena (RX tórax, R05X), 07:00 Diaz Chavez Pedro (TC cráneo,
  R51X), 08:00 Fernandez Quispe Rosa (RM cerebro, R42X). Diagnósticos presuntivos,
  observación "[SIMULACIÓN]". Atenciones firmadas y órdenes
  `OI-55540838-00000001..03` en **pendiente**: el imagenólogo las procesa en vivo.
- Las fechas (`created_at`/`firmado_at`) se ajustaron al 25/09 en hora de Lima
  (se guardan en UTC, +5 h). El triaje queda sin `realizado_por_id` (no se
  atribuyó a una enfermera real).
- Verificado con JWT contra 8010: el imagenólogo ve las 3 órdenes (200) y recibe
  403 en Consulta Externa; el médico ve sus 3 atenciones firmadas (200) y recibe
  403 en Imágenes.
- **Hallazgo pendiente**: Reque no tiene `sigarh_imagenologia` en `tenant_modules`,
  así que el catálogo no se puede mantener desde SIGARH hasta que se habilite.

### Hallazgo: pruebas y reportes sensibles a la hora (no corregido)
Entre las 19:00 y las 24:00 de Lima fallan 8 pruebas (`test_his`,
`test_firma_electronica`, `test_hospitalizacion.censo`, `test_informes`), porque
guardan `datetime.utcnow()` y filtran con `date.today()` local. Lo más probable
es que sea un bug real: los reportes filtran por fecha local columnas guardadas
en UTC, y una atención firmada de noche cae en el día siguiente. Está pendiente
decidir cómo manejar la zona horaria en todos los módulos.

### Despliegue
Backend compila e importa. Frontend compila (`npm run build` limpio). Pruebas
`test_imagenologia` 6/6 y `test_seguridad` 4/4. **Falta `nssm restart` de
HisErpBackend y HisErpFrontend**: la sesión no tuvo permiso para reiniciar
servicios. Hasta reiniciar, el backend en vivo no ve los cambios de schema
(`imagenologo` en los selects/validaciones, `prestaciones` en el historial) y el
frontend sigue sirviendo el build anterior. Los datos sí están en la BD.

### Rediseño de Imágenes → Atenciones (misma sesión)
Por qué el imagenólogo "no veía nada": las 4 pestañas de `ImagenesPanel.vue`
solo listan **movimientos** (`/movimientos`). Las órdenes pendientes que llegan
de Consulta Externa no aparecían en ninguna lista; solo se podían encontrar
buscando por número dentro de "Agregar". Cambios:
- Bandeja **"Órdenes por atender"** (`/ordenes?estado=pendiente`) con tarjetas
  (paciente, estudios y modalidad, indicación clínica, médico solicitante) y el
  botón **Agendar**, que abre el agendamiento con la orden cargada y precarga al
  técnico con el `empleado_id` de la sesión.
  `imagenes/service.py::list_orders` ahora devuelve `estudios` por orden (una
  sola consulta).
- Indicadores (pendientes/agendados/en proceso/informados), chips rápidos por
  estado, filtros avanzados plegables, badges de estado con color y fechas en
  dd/mm/aaaa (hora de Lima).
- El editor y el detalle pasan de estar debajo de la tabla a un **panel lateral**
  (se cierra con Escape o clic fuera), con un stepper Agendado → Toma → Informe
  validado. Las filas de la tabla son clicables.
Build limpio, `test_imagenologia` 6/6. Requiere `nssm restart` de ambos servicios.

## 11. Digitalización de HC con sistema externo (simulación, sesión 2026-09-24)

Pedido: un botón que traiga, desde otro sistema que escanea las HC físicas, el
**texto (OCR) y el fragmento de imagen** de cada hoja, identificando al paciente
por DNI/N.° de HC (en Reque son iguales). Antes solo existía la marca
`ClinicalRecord.is_digitized` (Marcar/Desmarcar), sin documentos.
- Tabla nueva `hc_documentos_digitalizados` (migración `a7d1c3e9b2f4`, aplicada
  en central, Reque y Lima). Guarda texto, imagen (data URI PNG), tipo, fecha,
  página, `sistema_origen` + `referencia_externa` (únicos, así que no se
  duplica), `sha256` como evidencia e `importado_por`. FKs RESTRICT a
  `clinical_records`/`patients`.
- `app/hospital/archivo_clinico/digitalizacion.py`: conector intercambiable
  (`settings.DIGITALIZACION_CONECTOR`, por defecto `"simulado"`, que lee los JSON
  de `backend/data/digitalizacion_simulada/`, ignorados por git). El conector
  real del proveedor solo tiene que implementar `buscar(identificadores) ->
  list[DocumentoExterno]`.
- `service.importar_digitalizacion`: solo acepta documentos cuyo
  `identificador_paciente` sea el DNI, el N.° de HC o un N.° de HC anterior de
  ESA historia (los demás van a `rechazados`). Omite los ya importados y marca
  `is_digitized=True` al importar al menos uno.
- Endpoints (gate `archivo_clinico`): `POST /historias/{id}/digitalizacion/importar`,
  `GET /historias/{id}/documentos?q=` (sin imagen) y `GET /historias/{id}/documentos/{doc}`.
- Frontend: botón **Digitalización** en cada HC (Historias Clínicas y HC
  Electrónica), que abre `HCDigitalizacionDrawer.vue`: Importar, lista de hojas,
  imagen con zoom, texto OCR con búsqueda resaltada y hash.
- Simulador: `scripts/generar_digitalizacion_simulada.py` genera 2 hojas
  (filiación con datos reales + nota de evolución marcada SIMULACIÓN) para los 3
  pacientes del flujo de Imágenes.
- Pruebas: `DigitalizacionHCTests` en `tests/test_archivo_clinico.py` (18/18).
  Verificado en vivo en Reque con JWT (importar 2, reimportar = 2 duplicados,
  búsqueda) y **revertido** después (0 documentos, `is_digitized` original).
- Pendiente para producción real: `normalizar_imagen` reconvierte a PNG RGBA
  (un JPEG escaneado de 90 KB queda en unos 410 KB en base64). Para volumen real
  conviene guardar el archivo original en disco u objeto y dejar en BD solo la ruta.

### Perfil y escritorio de Archivo Clínico (misma sesión)
- Nuevo tipo de cuenta hospitalaria **`archivo`**, en los mismos puntos que
  `imagenologo` (schemas SIGARH/Admin, selects, labels, `useRoleLabel`) más el
  `SystemRole` central `archivo`. `list_personal_archivo` ya filtraba por
  `role='archivo'`, pero ese tipo no existía, así que "Personal de Archivo"
  nunca listaba a nadie. Ahora sí.
- `SArchivoPanel.vue` (escritorio en `/app` para `role='archivo'`): accesos,
  indicadores (total, sin digitalizar, digitalizadas, % de avance), pendientes
  con botón **Digitalizar** (abre `HCDigitalizacionDrawer`) y últimas digitalizadas.
- Reque (`scripts/seed_perfil_archivo_reque.py`): RolSistema/Perfil `ARCHIVO`
  (módulos `["archivo_clinico"]`), empleado `PRUEBA REQUE, ARCHIVO CLINICO`
  (ADM, DNI 00009983) y cuenta `archivo.qa`. Verificado: módulos activos
  `['archivo_clinico']`, 403 en Imágenes y Consulta Externa, y aparece en
  Personal de Archivo.

### Escritorio de Imagenología y nombres reales (misma sesión)
- `SImagenologiaPanel.vue` (escritorio en `/app` para `role='imagenologo'`, antes
  caía en `DashboardGeneral` vacío): accesos, indicadores (órdenes por atender,
  agendados, tomados por informar, informes validados), tabla de órdenes
  pendientes con estudio y médico, y lista "Por informar" con enlace directo al
  detalle (`/app/imagenes/atenciones/{id}`).
- Empleados renombrados con nombres ficticios realistas (sin "PRUEBA"):
  00009981 **MONTALVO SANCHEZ, RICARDO ANDRES** (médico de las 3 órdenes),
  00009982 **HUAMAN TORRES, KARINA LIZBETH** (tecnóloga), 00009983 **CAMPOS
  VILCHEZ, JULIA ESTHER** (archivo). También se actualizaron `User.name` y
  `medico_nombre`/`usuario_nombre` en `cierre_evidencia` de las 3 atenciones.
  El hash `sha256` no cambia porque cubre `contenido`, no esos campos. Los
  registros de auditoría antiguos en central conservan el nombre anterior.
  Los usernames (`*.qa`) y el CMP `QA-CMP-IMG` no se cambiaron.

## 12. Ticket de cita (sesión 2026-09-24)
`consulta_externa/service.py::generar_comprobante_cita_pdf` pasó de constancia
A4 sin logo a **ticket de 80 mm** (ticketera térmica) con alto calculado según
el contenido: logo (`pdf_branding.logo_flowables`), nombre/RUC/dirección/teléfono
del Tenant, bloque destacado con **N.° de cupo** (posición del horario en la
programación), día, fecha y hora, estado, los mismos datos de antes más el
consultorio, **QR** (`CITA-xxxx|<uuid>`) e indicaciones. Hora de emisión en
America/Lima. Mismo endpoint (`/citas/{id}/comprobante.pdf`); el archivo ahora
se llama `ticket-CITA-xxxx.pdf`. Los botones pasaron a decir "Imprimir ticket".
Detalle del cálculo de alto: el Frame de reportlab resta 6 pt de padding por
lado, así que `util = 80mm - márgenes - 12`; sin eso se corta la última línea
o las tablas desbordan el ancho.
**Datos del Tenant Reque a revisar** (no se tocaron): el `logo_url` cargado es el
del "Hospital Iquitos César Garayar García", y no tiene RUC, dirección ni
teléfono, así que esa línea no sale en el ticket. El consultorio se llama
"Consultorio de prueba Reque - Medicina Interna".

## 13. Perfil de Farmacia verificado (sesión 2026-09-24)
Ya existían el rol SIGARH `FARMACEUTICO` (módulo `farmacia` completo), el perfil
"Farmaceutico - prueba dashboard" y la cuenta `farmacia.prueba`, **sin empleado
vinculado** (no se tocó; es de otro desarrollador). El QFA real del catálogo
(TORRES VASQUEZ, JOSE LUIS, colegiado y habilitado) no tenía cuenta.
`scripts/seed_perfil_farmacia_reque.py`: renombra el perfil a "Químico
farmacéutico" y crea `farmaceutico.qa` vinculada a ese QFA. Módulos: solo
`farmacia` (recetas y dispensación, movimientos de almacén, saldos,
farmacotecnia y reportes); Caja/SIS no le corresponden.
Verificado en vivo: 17 endpoints de lectura en 200 (incluidos los 6 reportes, el
kardex PDF, el CSV de saldos y el PDF de receta), 403 en Consulta Externa,
Imágenes, Caja, Archivo y Laboratorio, las 14 páginas del menú en 200 y la
**dispensación** de RX-2026-000002 (stock −1, receta "despachada", firmada por el
QFA) dentro de una transacción revertida: la receta sigue pendiente y el stock
en 1000.
**Brecha normativa pendiente de decidir**: `farmacia/service.py::dispense` no
valida que quien dispensa sea Químico Farmacéutico (profesión QFA, habilitado).
Cualquier cuenta con el módulo puede dispensar y solo queda su nombre. La
dispensación es un acto del QF (Manual de Buenas Prácticas de Dispensación,
RM 013-2009/MINSA; citar de forma conservadora). Hay que validarlo con el usuario
antes de endurecerlo, porque bloquearía a administradores que hoy dispensan.
También sigue abierto el hallazgo de "DIGEMID", que es un alias de Saldos (sección 8).

## 14. Perfil de Caja verificado (sesión 2026-09-25)
Ya existían el rol `CAJERO` (módulo `caja`) y el perfil "Cajero - prueba
dashboard". Su única cuenta, `cajero.prueba`, **no tiene empleado**, y como
`caja/service.py::abrir_sesion` exige `empleado_id` (422), **no podía abrir
turno**. Reque tampoco tenía **ninguna caja física** (`sigarh_cajas` vacía) y
tiene el **tarifario vacío**.
`scripts/seed_perfil_caja_reque.py`: perfil renombrado a "Cajero(a)" (módulos
`["caja"]`), caja física **"Caja 01 - Admisión" (CJ-01)**, empleado ficticio
**LOPEZ RIVERA, MARCO ANTONIO** (ADM, DNI 00009984, "Cajero - Caja Central") y
cuenta `cajero.qa`. No se crearon tarifas: los precios no se inventan.
Verificado en vivo: 7 endpoints de lectura en 200, 403 fuera del perfil y las 5
páginas del menú en 200. El flujo con escritura se probó en una transacción
revertida: abrir turno (S/ 100) → venta de farmacia con cuenta → cuenta con
pendiente S/ 2 → cobro en efectivo → pendiente 0 → comprobante PDF → cierre con
diferencia 0. Después quedaron 0 turnos, 0 cobros, stock intacto y caja cerrada.
Arreglado de paso: el generador de contraseñas de los seeds usaba `_` como
carácter especial, pero para `validar_password` es `\w`.

## 15. Tarifario: pantallas arregladas, cuentas de cita y datos de demo (sesión 2026-09-25)
**Bugs reales corregidos:**
- Las pantallas SIGARH → Config. financiera → Tarifario estaban desalineadas
  del modelo. Mandaban `nombre/categoria/precio_sis/precio_essalud/
  precio_particular`, cuando el modelo es `descripcion_servicio/tipo_servicio/
  especialidad_id/seguro_id/precio`: crear devolvía siempre 422 y el listado
  mostraba S/ 0.00. Además los tipos ("CONSULTA", "IMAGENOLOGÍA"...) nunca
  coincidían con lo que busca Caja (`CONSULTA_EXTERNA`, `EMERGENCIA`). Se rehizo
  con `components/TarifaForm.vue` (crear/editar) y un `index.vue` con
  especialidad, seguro, filtro por tipo y precio real. `/sigarh/rrhh/especialidades`
  ahora también acepta `sigarh_config_financiera.tarifario` como referencia.
- **Las citas nunca recibían `numero_cuenta`**, así que Caja no podía encontrar
  ni cobrar consultas (Emergencia sí generaba `EMG-...`). `create_cita` ahora
  asigna `CE-<año>-<n>` con `_numero_cuenta_cita` (correlativo atómico en
  `imagen_correlativos`, tipo `CTA-CE-<año>`). Las órdenes de imagen/lab de esa
  consulta heredan la cuenta.
- `tests/test_firma_electronica.py`: el médico del fixture no tenía PIN y la
  prueba no lo enviaba (firmar exige PIN desde la migración `firma_pin_e_imagen`).
  Suite completa: 169/169, excepto el caso nocturno UTC/Lima conocido.
**Datos de DEMO** (`scripts/seed_tarifario_demo_reque.py`, precios
REFERENCIALES, no oficiales): 10 tarifas (consulta general S/ 15, Medicina
Interna S/ 20, SIS S/ 0; emergencia S/ 30, SIS S/ 0, SOAT S/ 60; 3
procedimientos; día-cama S/ 40), precios de imagen (RX tórax S/ 35, TC cráneo
S/ 180, RM cerebro S/ 450) y cuentas CE-2026-000001..003 para las 3 citas del
25/09. Verificado con `cajero.qa`: las 3 cuentas muestran consulta S/ 20.00
pendiente.

## 16. PDF de Historia Clínica con formato NTS N° 139-MINSA/2018/DGAIN (sesión 2026-09-25)
Fuente: NTS N° 139-MINSA/2018/DGAIN "Norma Técnica de Salud para la Gestión de
la Historia Clínica", RM N° 214-2018/MINSA, modificada por RM N° 265-2018/MINSA
(PDF oficial: bvs.minsa.gob.pe/local/MINSA/4379.pdf). Numerales usados: 4.2.1,
4.2.6, 4.2.9, 4.2.23, 5.1.1 y 5.2.1 (1.2 hospitales).
- `app/hospital/archivo_clinico/pdf_minsa.py` reemplaza el `render` genérico de
  `pdf.py` (eliminado; `collect`, `SOURCES`, `scalar` y `evidence_status` se
  mantienen). Encabezado en cada hoja con N° de HC, apellidos y nombres (4.2.6).
  Estructura:
  - I. Identificación del paciente y de la IPRESS (+ observaciones de la HC).
  - II. Antecedentes (solo en la HC completa; la ficha no lleva datos sensibles).
  - III. Consulta externa estructurada (`collect_consultas`): enfermedad
    actual, antecedentes de la atención, funciones vitales, examen, CIE-10 con
    P/D/R, plan de trabajo (órdenes lab/imagen, interconsultas, referencias),
    tratamiento con receta, destino y firma con CMP/RNE, hash y verificación de
    integridad. En atenciones firmadas el contenido sale de
    `cierre_evidencia.contenido`.
  - IV. Información complementaria: todo lo demás, incluida cualquier atención
    que no se haya podido estructurar; ninguna se pierde.
- Los campos exigidos que el sistema **no captura** se imprimen "No registrado"
  (en ámbar): religión, grupo sanguíneo y Rh, familiar/acompañante responsable,
  código RENIPRESS, tiempo de enfermedad, funciones biológicas y fecha de
  próxima cita. **Propuesto al usuario agregarlos** (pendiente de su decisión).
- Bug corregido: `Triaje.imc` y el PDF daban IMC imposible (297888) cuando la
  talla estaba en metros (1.65). Si el valor es < 3 se interpreta como metros.
- Pruebas: `tests/unit/test_hc_pdf_render.py` apunta a `pdf_minsa.render` (5/5)
  e integración `test_hc_pdf` 11/11; suite completa 169/169. Hay 2 fallos
  preexistentes ajenos en `tests/unit/test_auditoria_fallback.py`: `audit.py`
  ahora devuelve `errores` y la prueba no lo espera.

## 17. PDFs de Imágenes rediseñados (sesión 2026-09-25)
`app/hospital/imagenes/pdf.py` reemplaza el `pdf_document` genérico de
`imagenes/service.py` (eliminado junto con el antiguo cuerpo de `movement_pdf`).
- **Ticket** (`ticket_pdf`): ticketera de 80 mm con alto según contenido, igual
  que el ticket de cita. Lleva logo, fecha programada y N° de atención
  destacados, datos del paciente, médico solicitante, cuenta y tecnólogo,
  estudios con modalidad e importe en S/ con 2 decimales, total "referencial
  (no es comprobante de pago)" y QR con N° de atención + N° de orden.
- **Informe** (`informe_pdf`, A4): encabezado en cada hoja con N° HC y paciente
  (NTS 139, 4.2.6), datos del paciente (edad a la fecha del estudio), datos del
  estudio, indicación clínica y, por estudio, modalidad, técnica, hallazgos e
  impresión diagnóstica destacada. Cierra con la validación: nombre, profesión y
  colegiatura, resueltos por `service._validador` desde `validado_por`
  ("Nombre (uuid)" → User → Empleado → Profesión) (4.2.1).
- Bug corregido: el PDF anterior mostraba horas en UTC ("Toma de estudio
  (UTC)"); ahora todas salen en hora de Lima.
- Verificado: `test_imagenologia` 6/6, tickets reales de MI-…001..003 en 200 vía
  API y el flujo tomar → informar → validar → informe PDF en una transacción
  revertida (MI-…002 sigue "agendado").
- **Brecha a decidir con el usuario**: hoy cualquier cuenta con el módulo
  `imagenes`, incluido el tecnólogo, puede validar el informe. El informe
  diagnóstico lo emite el médico (radiólogo); falta decidir si se restringe
  la validación a profesión MED.

## 18. Datos de demo para el escritorio SIGARH, solo Reque (sesión 2026-09-25)
El escritorio SIGARH (`app/sigarh/dashboard/service.py`) salía casi vacío en
Reque: 0 asistencia, 0 vacaciones/licencias/papeletas/cambios de turno.
`scripts/seed_dashboard_sigarh_reque.py` (solo `his_hospital_reque`, repetible,
`--borrar` para quitarlo) carga sobre los 19 empleados reales: 464 marcaciones
(lunes a viernes, últimas 5 semanas), 14 vacaciones/licencias/justificaciones
(2 vacaciones y 1 licencia vigentes hoy, pendientes), 8 papeletas y 4 cambios
de turno en 6 meses. Todo va marcado con `registrado_por = "DEMO SIGARH"` y
`numero_documento DEMO-...`. Camas H30118/H30119 quedan RESERVADA y H30120
MANTENIMIENTO; nunca OCUPADA, porque eso lo da una hospitalización real.
**No se tocó código**, para no afectar a otros hospitales. Pendiente de decidir:
el gráfico "altas de empleados por mes" usa `Empleado.created_at` (fecha de
registro en el sistema) en vez de `fecha_ingreso` (inicio laboral), por eso
muestra una sola barra en setiembre.

### Catálogos RR.HH. y paginación de asistencia (misma sesión)
- **Paginación en el servidor** de `GET /sigarh/rrhh/asistencia`
  (`page`, `page_size` ≤ 200, por defecto 25). Ahora devuelve `AsistenciaPagina`:
  `items`, `total`, `tardanzas`, `ausentes` y `minutos_tardanza`, con los totales
  calculados sobre TODO el filtro. Orden estable: fecha desc, empleado, id.
  Solo lo consumía `pages/sigarh/rrhh/asistencia/index.vue`, que ahora tiene
  selector 25/50/100, primera/anterior/siguiente/última y "Mostrando X–Y de N";
  las tarjetas usan los totales del servidor. Este cambio de código aplica a
  todos los hospitales, porque es la misma pantalla.
- `scripts/seed_catalogos_rrhh_reque.py` (solo Reque, idempotente): 12 motivos
  de justificación institucionales (VAC, DM, ENF-FAM, FALL, MAT, PAT, LACT, CAP,
  COM, CIT, ONO, OTR), descritos sin citar normas, y una tolerancia por cada uno
  de los 4 grupos ocupacionales (10 min por marcación / 15 min al día,
  referencial y editable). Vincula a su motivo las 14 justificaciones de la demo
  SIGARH. Nota: la tolerancia la aplica `_calcular_tardanza` solo a registros
  nuevos o editados; las marcaciones de la demo no se recalcularon.

### Bug: "Estado de Cambio de Turno" daba 500 (misma sesión)
`CambioTurnoResponse` heredaba de `CambioTurnoCreate` y arrastraba el validador
de creación "La fecha original no puede ser una fecha pasada". Por eso
`GET /sigarh/movimientos/cambio-turno` (y aprobar o rechazar) fallaba con
ResponseValidationError apenas existía una solicitud con fecha pasada. Esto
pasaría también con datos reales; la demo solo lo expuso. Se separó en
`CambioTurnoBase` (campos), `CambioTurnoCreate(Base)` (validaciones de
creación) y `CambioTurnoResponse(Base)`. Barrido de todo `app/**/schemas.py`:
era el único Response que heredaba validaciones con fecha actual. Verificado
en Chrome headless con sesión SIGARH real: cambio de turno, vacaciones,
licencias, papeletas, justificaciones, asistencia, tolerancias, motivos,
camas y escritorio, todas sin errores de API.
Herramienta de QA: `scratchpad/cdp_asistencia.py <ruta>` abre una ruta SIGARH
en Chrome headless con sesión real. En Git Bash hay que usar
`MSYS_NO_PATHCONV=1`, si no convierte "/sigarh/..." en una ruta de Windows.

### Médicos para Creación de Roles · Pediatría (misma sesión)
`GET /sigarh/creacion-roles/personal-disponible` filtra por el servicio del rol
y por categoría (tipo de trabajador → profesión → grupo ocupacional). Pediatría
solo tenía 1 médico. `scripts/seed_medicos_pediatria_reque.py` (solo Reque,
idempotente por DNI 00009970..78) agrega 9 pediatras ficticios con el perfil
laboral del pediatra existente (00009992): vínculo, jornada de 150 h con
sustento, CMP habilitado y especialidad Pediatría validada con RNE. CMP/RNE
usan el formato de prueba "CMP-REQ-…"/"RNE-REQ-…". Verificado vía API: los
roles de Pediatría 09 y 10/2026 listan 10 médicos. Cuidados Intensivos sigue
con 0 médicos (sus roles en borrador no tienen a quién programar).

### Médicos por servicio para Creación de Roles (misma sesión)
`scripts/seed_medicos_servicios_reque.py` (solo Reque, idempotente por DNI
000098xx) agrega 44 médicos ficticios con todo lo que exige
`diagnosticar_rol`: profesión MED, tipo de trabajador (Nombrado/CAS), nivel
MED-*, grupo, servicio y departamento, ingreso, vínculo del catálogo
(276_NOMBRADO / 1057_CONTRATADO), jornada de 150 h con sustento "Dato de
prueba…", CMP habilitado y especialidad DEL servicio validada con RNE.
Resultado (médicos disponibles para rol): Anestesiología 6, Apoyo Diagnóstico 6
(3 radiólogos), Cirugía 6, Cuidados Intensivos 6, Gineco-Obstetricia 6,
Medicina 7, Emergencias 6, Pediatría 10, Rehabilitación 4. A Montalvo (00009981)
le faltaban nivel, jornada, sustento y especialidad: se completaron (MED-2, 150
h, Medicina Interna validada).

### Diálogo de confirmación propio en lugar de confirm() nativo (misma sesión)
El navegador mostraba "hospital-reque.techquk.com dice…" (confirm nativo) en 35
acciones (eliminar, quitar, enviar/aprobar roles, firmar, cerrar caso…).
`composables/useConfirmar.ts` (`await confirmar(mensaje, {titulo, aceptar,
peligro})` → Promise<boolean>) + `components/AppConfirmDialog.vue`, montado
una vez en `app.vue` con Teleport a body. Detecta acciones destructivas
(eliminar/quitar/desactivar/anular…): botón rojo y título "Confirmar
eliminación". Esc cancela, Enter acepta, y agrega "¿" si falta. Los 36 usos (35 en
páginas y componentes, más `composables/useCatalogo.ts`) se reemplazaron; `quitarPersonal`
de creacion-roles `[id].vue` pasó a async.
Luego se agregó `pedirTexto(mensaje, {tipo, multilinea, placeholder})` → Promise<string|null> (misma semántica que prompt) y se reemplazaron los 10 `prompt()` nativos (Banco de Sangre, Hemodiálisis, Medicina Física, Procedimientos, TeleSalud); peso y EVA piden número, hallazgos usan textarea. Quedan 0 confirm/alert/prompt nativos. Verificado en Chrome headless:
Tolerancias → Eliminar abre el diálogo propio, y Cancelar lo cierra sin borrar.
Regla para código nuevo: no usar confirm()/prompt()/alert() nativos, sino `useConfirmar()`.

### Config. Farmacia con datos, sidebar SIGARH alineado e íconos rotos (misma sesión)
- `scripts/seed_config_farmacia_reque.py` (solo Reque, idempotente por código,
  vía `config_farmacia/service.py` y sus esquemas): 4 almacenes nuevos (ALM-01
  central, FAR-02 emergencia 24 h, DU-01 dosis unitaria, LAB-01 laboratorio;
  total 5), los 5 medicamentos existentes completados (DCI, concentración,
  forma, vía, ATC, presentación, condición de venta) y 20 nuevos de uso
  hospitalario (25 en total; diazepam y morfina controlados/fiscalizados;
  insulina NPH y oxitocina con cadena de frío 2–8 °C). Registro sanitario,
  laboratorio y precio SISMED quedan vacíos a propósito; el precio de
  referencia es de demo. Los tipos de producto (Medicamento, Dispositivo médico,
  Producto sanitario) van en `sigarh_catalogos` categoría `tipos_producto`, que
  es lo que lee `/sigarh/config-farmacia/tipos-producto`. **Ojo**: NO van en
  `sigarh_catalogos_farmacia`; ahí se insertaron por error y se borraron.
- Sidebar SIGARH (`layouts/sigarh.vue`): los botones de grupo y subgrupo
  centraban el texto (comportamiento por defecto de <button>) y "Infraestructura
  Hospitalaria", al ocupar dos líneas, quedaba desalineado. Se agregó
  `text-left`, `min-w-0 flex-1` y `shrink-0` en los íconos. Verificado: todas
  las etiquetas empiezan en x=42.
- 6 íconos inexistentes en Heroicons (recuadros vacíos, 50 usos): baby→cake/
  face-smile, barcode→hashtag, circle→minus-circle, pencil-circle→pencil-square,
  snowflake→cloud, target→flag (antes sum→calculator). Comprobado contra
  `/api/_nuxt_icon/heroicons.json`: 170 íconos usados, 0 inexistentes.

## 19. Infraestructura con datos y sin etiquetas "prueba/simulado/demo" en Reque (sesión 2026-09-25)
- `scripts/seed_infraestructura_reque.py` (solo Reque, idempotente):
  - **Catálogos**: 62 valores en 16 categorías de `CATEGORIAS_CATALOGO`, más
    los 3 `tipos_producto` = 65. Se usan los MISMOS códigos que registra la
    aplicación (estados de cita, FormaPago de Caja, estados de emergencia,
    destino ALTA/HOSPITALIZACION/REFERENCIA, P/D/R, DNI/CE/PASAPORTE…).
    `tipos_cama` alimenta el selector de Camas e incluye "GENERAL".
  - `tipos_grupo_ocupacional`: los grupos en uso NO se pudieron reclasificar,
    porque un trigger de la BD lo impide ("Catálogo utilizado; conserve el
    registro y cree una nueva versión"). No se forzó.
  - **Consultorios**: 14 (01–14, uno o dos por especialidad con médicos),
    todos en "Primer piso", con equipamiento básico más el específico. El
    consultorio existente (id 3c28e5dd…, usado por agendas y citas) se renombró
    de "Consultorio de prueba Reque - Medicina Interna" a "Consultorio 01 -
    Medicina Interna", conservando su id.
- **Etiquetas visibles reemplazadas** a pedido del usuario:
  - el empleado 00009991 (id e240638f…, antes "REQUE SIMULADO, MEDICO DE
    PRUEBA") ahora es **BENAVIDES SALDAÑA, ORLANDO ENRIQUE**; se actualizaron
    también su cuenta y el `medico_nombre` de su evidencia de firma (fuera del
    hash);
  - perfiles "Laboratorista - prueba dashboard" → "Laboratorista" y "Autor
    tecnico de prueba Reque" → "Autor técnico de roles";
  - programación "Demo: …" y el movimiento de farmacia "…para demo";
  - los 490 registros de RR. HH. pasaron de `registrado_por` "DEMO SIGARH" a
    "Oficina de RR. HH." y los documentos DEMO-* a VAC/LIC/JUS/PAP/CT-2026-NNN.
    `seed_dashboard_sigarh_reque.py --borrar` ahora usa esa marca;
  - se quitó el prefijo "Dato de prueba:" del sustento de jornada;
  - los JSON de digitalización se regeneraron sin "SIMULADO".
- **No se tocó**: las 3 atenciones firmadas del flujo Paxera conservan
  "[SIMULACIÓN]" en observaciones, porque está dentro de
  `cierre_evidencia.contenido`, cubierto por el SHA-256, y cambiarlo haría que la
  HC marque "ALERTA: la evidencia no coincide". Tampoco los usernames `*.qa`.
- **Paginación en Infraestructura** (Catálogos y Consultorios): la hace el
  navegador con `composables/usePaginacion.ts` y
  `components/SigarhPaginacion.vue` (10/25/50 por página, primera/anterior/
  siguiente/última, "Mostrando X–Y de N"). No se cambió la API porque la lista
  completa de catálogos la usan otras pantallas (p. ej. el selector de tipos de
  cama). Verificado en Chrome: Catálogos 65 → 7 páginas; Consultorios 14 → 2.
  Por indicación del usuario, en este trabajo NO se toca el panel hospitalario.

## 20. Datos en Admisión del panel hospitalario: Altas, Anuncios, Lista de Espera, Mensajito (Reque, sesión 2026-09-25)

Script `backend/scripts/seed_admision_reque.py` (solo Reque; se puede volver a ejecutar sin duplicar nada). No se cambió
código de la aplicación: todo pasa por las funciones reales de `app/hospital/admision/service.py` y
`app/hospital/emergencia/service.py`.
- **Anuncios (5)**: avisos de Admisión publicados por la cuenta de Archivo (Campos Vilchez).
- **Lista de espera (8)**: pacientes reales en servicios y especialidades que tienen médicos (2 urgentes).
- **Altas (4 nuevas + 2 existentes de Hospitalización)**: flujo completo de Emergencia. Pasa por admisión, triaje
  prioridad III, atención con destino ALTA y CIE-10 (S934, K297, J039, G442), y se firma con el PIN del médico
  Montalvo. Genera EMG-2026-000012 a 000015.
  Uso: `PIN_FIRMA=<pin> venv/Scripts/python.exe -m scripts.seed_admision_reque`. Si el PIN es incorrecto, el script
  se detiene antes de crear cualquier alta.
- **Mensajito (10)**: mensajes entre las cuentas *.qa. Solo el perfil `administrador` tiene el módulo Admisión, por
  eso la bandeja visible es la del rol administrador (5 mensajes). Las demás cuentas reciben 403 en Mensajito.
- Nota: `list_altas` solo incluye las atenciones de Emergencia con destino `ALTA`. Las de destino `AMBULATORIA` dejan
  la admisión en estado "atendido" (no "alta") y no aparecen en Altas. Es coherente con `firmar_atencion_emergencia`
  y no se modificó.
- Pendiente de decidir con el usuario:
  - el autor del anuncio se muestra como "Nombre (uuid)" porque `AdmisionExtraPanel.vue` imprime `publicado_por`
    tal cual;
  - quedan registros antiguos de Lennart: el mensaje "zz" y dos anuncios inactivos ("Prueba de verificacion", "A").
    No se borraron.
- Verificado con JWT real (API 200) y en Chrome sin interfaz en /app/admision/{altas-pacientes,lista-espera,anuncios,mensajito}.
