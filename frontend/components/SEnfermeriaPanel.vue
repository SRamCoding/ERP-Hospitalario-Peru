<script setup lang="ts">
const { api } = useApi()
const { link, gruposVisibles } = useHospitalNav()
const auth = useAuthStore()
const cargando = ref(false)
const error = ref('')
const ultimaActualizacion = ref('')
const fecha = ref(new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Lima' }).format(new Date()))
const citas = ref<any[]>([])
const triajes = ref<any[]>([])
const hospitalizaciones = ref<any[]>([])

const permisos = computed(() => auth.user?.active_modules || [])
const puedeConfirmar = computed(() => hospitalPuede(permisos.value, 'consulta_externa.confirmacion'))
const puedeTriaje = computed(() => hospitalPuede(permisos.value, 'consulta_externa.triaje'))
const puedeSeguimiento = computed(() => hospitalPuede(permisos.value, 'hospitalizacion.seguimiento'))
const sinTriaje = computed(() => triajes.value.filter(x => !x.paso_triaje))
const fechaTexto = (v: string) => v ? v.slice(0, 10).split('-').reverse().join('/') : '—'

const nombreCorto = computed(() => (auth.user?.name || 'Usuario').split(' ')[0])
const horaActual = new Date().getHours()
const saludo = computed(() => horaActual < 12 ? 'Buenos días' : horaActual < 19 ? 'Buenas tardes' : 'Buenas noches')
const fechaLarga = computed(() => new Date().toLocaleDateString('es-PE', { weekday: 'long', day: '2-digit', month: 'long', year: 'numeric' }))

const accesos = computed(() => {
  const allowed = new Set(gruposVisibles.value.flatMap(group => group.items.map(item => item.path)))
  return [
    { label: 'Citas por confirmar', path: '/app/consulta-externa/citas-por-confirmar', icon: 'i-heroicons-clock' },
    { label: 'Registro de triaje', path: '/app/consulta-externa/triaje', icon: 'i-heroicons-heart' },
    { label: 'Seguimiento del paciente', path: '/app/hospitalizacion/seguimiento-paciente', icon: 'i-heroicons-magnifying-glass-circle' },
    { label: 'Panel de camas', path: '/app/hospitalizacion/panel-camas', icon: 'i-heroicons-home' },
  ].filter(action => allowed.has(action.path))
})

async function cargar() {
  cargando.value = true
  error.value = ''
  try {
    const [confirmaciones, pendientes, internados] = await Promise.all([
      puedeConfirmar.value ? api<any[]>(`/app/consulta-externa/citas?estado=separada&fecha=${fecha.value}`) : Promise.resolve([]),
      puedeTriaje.value ? api<any[]>(`/app/consulta-externa/triaje/pendientes?fecha=${fecha.value}`) : Promise.resolve([]),
      puedeSeguimiento.value ? api<any>('/app/hospitalizacion/hospitalizaciones?estado=internado&page_size=100') : Promise.resolve({ items: [] }),
    ])
    citas.value = confirmaciones
    triajes.value = pendientes
    hospitalizaciones.value = internados.items || []
    ultimaActualizacion.value = new Date().toLocaleTimeString('es-PE', { hour: '2-digit', minute: '2-digit' })
  } catch (e) {
    error.value = apiErr(e, 'No se pudo cargar el panel de Enfermería')
  } finally {
    cargando.value = false
  }
}

onMounted(cargar)
</script>

<template>
  <div class="dash-container">
    <section class="quick-start" aria-labelledby="quick-start-title">
      <h1 id="quick-start-title">&iquest;Qu&eacute; deseas <span>realizar hoy?</span></h1>
      <div class="quick-grid">
        <NuxtLink v-for="action in accesos" :key="action.path" :to="link(action.path)" class="quick-card">
          <UIcon :name="action.icon" class="quick-card-icon" />
          <span>{{ action.label }}</span>
        </NuxtLink>
      </div>
      <p v-if="!accesos.length" class="quick-empty">Los accesos se mostrar&aacute;n seg&uacute;n los m&oacute;dulos habilitados para tu cuenta.</p>
    </section>

    <header class="workspace-header">
      <div>
        <p class="workspace-section">Panel de enfermería</p>
        <h2 class="dash-title">{{ saludo }}, {{ nombreCorto }}</h2>
        <p class="dash-subtitle cap">{{ fechaLarga }}</p>
      </div>
      <div class="workspace-actions">
        <label class="date-field">Fecha<input v-model="fecha" type="date" class="input-clinical" @change="cargar" /></label>
        <span class="update-time" role="status">{{ cargando ? 'Actualizando...' : ultimaActualizacion ? `Actualizado ${ultimaActualizacion}` : 'Sin actualizar' }}</span>
        <button class="btn-secondary" :disabled="cargando" @click="cargar">
          <UIcon name="i-heroicons-arrow-path" class="w-4 h-4" :class="{ 'animate-spin': cargando }" />
          Actualizar
        </button>
      </div>
    </header>
    <div class="section-heading"><h2>Resumen del día</h2><span>Datos en vivo</span></div>

    <div v-if="error" class="error-banner">
      <UIcon name="i-heroicons-exclamation-triangle" class="w-4 h-4 shrink-0" />
      {{ error }}
    </div>

    <!-- ============ KPIs ============ -->
    <section class="stats-row">
      <NuxtLink v-if="puedeConfirmar" :to="link('/app/consulta-externa/citas-por-confirmar')" class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-calendar-days" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : citas.length }}</span>
        <span class="stat-label">Citas por confirmar</span>
        <span class="stat-hint">Pacientes que esperan admisión asistencial</span>
      </NuxtLink>
      <NuxtLink v-if="puedeTriaje" :to="link('/app/consulta-externa/triaje')" class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-heart" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : sinTriaje.length }}</span>
        <span class="stat-label">Triajes pendientes</span>
        <span class="stat-hint">Citas confirmadas sin signos vitales</span>
      </NuxtLink>
      <NuxtLink v-if="puedeSeguimiento" :to="link('/app/hospitalizacion/seguimiento-paciente')" class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-building-office-2" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : hospitalizaciones.length }}</span>
        <span class="stat-label">Pacientes hospitalizados</span>
        <span class="stat-hint">Seguimiento y notas de Enfermería</span>
      </NuxtLink>
    </section>

    <!-- ============ COLA DE TRIAJE ============ -->
    <section v-if="puedeTriaje" class="panel">
      <div class="panel-header">
        <h2 class="panel-title">
          <UIcon name="i-heroicons-heart" class="w-4 h-4" />
          Cola de triaje
        </h2>
        <div class="panel-header-right">
          <span class="panel-tag">{{ fechaTexto(fecha) }}</span>
          <NuxtLink :to="link('/app/consulta-externa/triaje')" class="panel-link">Ver bandeja →</NuxtLink>
        </div>
      </div>
      <div v-if="cargando" class="loading-state">
        <UIcon name="i-heroicons-arrow-path" class="w-5 h-5 animate-spin" />
      </div>
      <div v-else-if="triajes.length" class="table-wrap">
        <table class="flat-table">
          <thead>
            <tr>
              <th>Hora</th>
              <th>Paciente</th>
              <th>Servicio</th>
              <th>Médico</th>
              <th>Estado</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in triajes.slice(0, 8)" :key="item.cita_id">
              <td class="mono">{{ item.hora_inicio }}</td>
              <td class="strong">{{ item.paciente_nombre }}</td>
              <td>{{ item.especialidad_nombre || item.servicio_nombre || '—' }}</td>
              <td>{{ item.medico_nombre }}</td>
              <td>
                <NuxtLink :to="link(item.paso_triaje ? `/app/consulta-externa/triaje/${item.cita_id}` : `/app/consulta-externa/triaje/create?cita=${item.cita_id}`)" class="panel-link">
                  {{ item.paso_triaje ? 'Registrado' : 'Registrar' }}
                </NuxtLink>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <p v-else class="empty-hint">No hay pacientes pendientes para esta fecha.</p>
    </section>
  </div>
</template>

<style scoped>
/* Colores y tipografía: heredados de .app-shell (assets/css/hospital-theme.css),
   no se redefinen acá. Mismo lenguaje visual plano que SMedicoPanel.vue /
   DashboardGeneral.vue. */
.dash-container { background: var(--mist); max-width: none; min-height: 100%; margin: 0 auto; padding: 1.5rem 2rem 3rem; }

.quick-start { max-width:1280px; margin:0 auto; padding:40px 0 48px; }
.quick-start h1 { margin:0 0 52px; text-align:center; color:#081b3d; font-size:clamp(25px, 2.5vw, 36px); font-weight:600; line-height:1.35; letter-spacing:-.7px; }
.quick-start h1 span { color:#009eb2; }
.quick-grid { display:flex; flex-wrap:wrap; justify-content:center; gap:24px; }
.quick-card { flex:0 1 calc((100% - 72px) / 4); min-width:0; min-height:174px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:18px; padding:24px 18px; border:1px solid transparent; border-radius:20px; background:#fff; color:#081b3d; box-shadow:0 16px 30px rgba(22,38,62,.08); text-decoration:none; text-align:center; font-size:16px; font-weight:400; line-height:1.4; transition:border-color .15s, box-shadow .15s; }
.quick-card-icon { width:52px; height:52px; color:#00abc4; flex-shrink:0; }
.quick-card:hover { border-color:#00abc4; box-shadow:0 12px 24px rgba(22,38,62,.12); }
.quick-empty { text-align:center; color:var(--ink-soft); font-size:14px; }
@media(max-width:1100px) { .quick-card { flex-basis:calc((100% - 24px) / 2); } }
@media(max-width:540px) { .quick-start { padding:20px 0 32px; } .quick-start h1 { margin-bottom:28px; } .quick-grid { gap:14px; } .quick-card { flex-basis:100%; min-height:148px; } }

.workspace-header { display:flex; justify-content:space-between; align-items:center; gap:24px; padding:4px 0 24px; margin-bottom:24px; border-bottom:1px solid var(--line); flex-wrap: wrap; }
.workspace-section { font-size:12px; color:var(--ink-soft); margin:0 0 6px; }
.dash-title { font-size:24px; line-height:1.3; font-weight:600; color:var(--ink); margin:0; }
.dash-subtitle { font-size:13px; color:var(--ink-soft); margin:8px 0 0; }
.dash-subtitle.cap { text-transform:capitalize; }
.workspace-actions { display:flex; align-items:center; gap:16px; flex-wrap:wrap; }
.date-field { display: flex; align-items: center; gap: 0.5rem; font-size: 12px; color: var(--ink-soft); }
.date-field .input-clinical { padding: 0.375rem 0.625rem; font-size: 13px; }
.update-time { font-size:12px; color:var(--ink-soft); }
.btn-secondary { display:inline-flex; align-items:center; gap:8px; background:var(--paper); border:1px solid var(--line); border-radius:6px; padding:9px 14px; color:var(--ink); font-size:13px; cursor:pointer; }
.btn-secondary:hover { background:var(--mist); }
.btn-secondary:disabled { opacity:.6; cursor:wait; }
.section-heading { display:flex; justify-content:space-between; gap:12px; align-items:center; margin-bottom:12px; }
.section-heading h2 { font-size:14px; font-weight:500; margin:0; }
.section-heading span { color:var(--ink-soft); font-size:12px; }
a:focus-visible, button:focus-visible { outline:2px solid var(--teal); outline-offset:3px; }

.error-banner { display: flex; align-items: center; gap: 0.75rem; padding: 0.75rem 1rem; border-radius: 10px; background: var(--alert-soft); color: var(--alert); font-size: 0.875rem; margin-bottom: 1.5rem; }
.empty-hint { color: var(--ink-soft); font-size: 0.875rem; padding: 1rem 0; }

/* ============ KPIs ============ */
.stats-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }
.stat-card { display: flex; flex-direction: column; gap: 0.375rem; padding: 1.125rem 1.25rem; border-radius: 8px; border: 1px solid var(--line); background: var(--paper); box-shadow: none; text-decoration: none; transition: transform 0.2s ease, box-shadow 0.2s ease; }
.stat-card:hover { border-color: var(--teal); background: #f9fbfd; }
.stat-top { display: flex; align-items: center; justify-content: space-between; }
.stat-icon { width: 24px; height: 24px; color: var(--ink-soft); border-radius: 12px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.stat-num { font-size: 1.5rem; font-weight: 600; color: var(--ink); line-height: 1.2; letter-spacing: -0.02em; }
.stat-label { font-size: 0.8125rem; color: var(--ink-soft); font-weight: 500; }
.stat-hint { font-size: 0.6875rem; color: var(--ink-soft); opacity: 0.85; }

/* ============ PANEL ============ */
.panel { background: var(--paper); border-radius: 8px; border: 1px solid var(--line); padding: 1.25rem; box-shadow: none; min-width: 0; }
.panel-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; flex-wrap: wrap; gap: 0.5rem; }
.panel-header-right { display: flex; align-items: center; gap: 0.75rem; }
.panel-title { font-size: 0.9375rem; font-weight: 500; color: var(--ink); margin: 0; display: flex; align-items: center; gap: 0.5rem; }
.panel-tag { font-size: 0.6875rem; font-weight: 600; color: var(--ink-soft); background: var(--mist); padding: 0.2rem 0.5rem; border-radius: 999px; }
.panel-link { font-size: 0.75rem; color: var(--teal); text-decoration: none; font-weight: 600; }
.panel-link:hover { text-decoration: underline; }
.loading-state { display: flex; align-items: center; justify-content: center; padding: 1.5rem; }

/* ============ TABLA ============ */
.table-wrap { overflow-x: auto; }
.flat-table { width: 100%; border-collapse: collapse; text-align: left; }
.flat-table thead th { font-size: 0.75rem; font-weight: 600; color: var(--ink-soft); padding: 0.5rem 0.75rem; border-bottom: 1px solid var(--line); background: var(--mist); }
.flat-table tbody td { padding: 0.625rem 0.75rem; font-size: 0.8125rem; color: var(--ink); border-bottom: 1px solid var(--line); }
.flat-table tbody tr:last-child td { border-bottom: none; }
.flat-table .mono { font-variant-numeric: tabular-nums; }
.flat-table .strong { font-weight: 600; }

@media (max-width: 640px) {
  .dash-container { padding: 1rem 1rem 2rem; }
  .workspace-header { align-items:flex-start; flex-direction:column; gap:16px; }
  .dash-title { font-size: 1.5rem; }
  .stats-row { grid-template-columns: 1fr; }
}
</style>
