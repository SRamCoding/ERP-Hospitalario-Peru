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
        <p class="workspace-section">Panel del médico</p>
        <h2 class="dash-title">{{ saludo }}, Dr(a). {{ nombreCorto }}</h2>
        <p class="dash-subtitle cap">{{ fechaLarga }}</p>
      </div>
      <div class="workspace-actions">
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
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-clipboard-document-check" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : kpis.citas_hoy_total }}</span>
        <span class="stat-label">Citas de hoy</span>
      </div>
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-clock" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : kpis.citas_hoy_pendientes }}</span>
        <span class="stat-label">Por atender hoy</span>
      </div>
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-check-circle" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : kpis.citas_hoy_atendidas }}</span>
        <span class="stat-label">Atendidas hoy</span>
      </div>
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-user-group" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : kpis.pacientes_semana }}</span>
        <span class="stat-label">Pacientes esta semana</span>
      </div>
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-calendar-days" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : kpis.jornadas_mes }}</span>
        <span class="stat-label">Jornadas este mes</span>
      </div>
    </section>

    <!-- ============ CHARTS ============ -->
    <section class="charts-row">
      <div class="panel chart-panel chart-panel--wide">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-presentation-chart-line" class="w-4 h-4" />
            Mis citas de la semana
          </h2>
          <span class="panel-tag panel-tag--accent">
            <UIcon name="i-heroicons-check-circle" class="w-3 h-3" /> Datos reales · 7 días
          </span>
        </div>
        <div class="chart-body">
          <ClientOnly>
            <ApexChart type="area" height="260" :options="serieChartOptions" :series="[{ name: 'Citas', data: serieSemana.map(d => d.citas) }]" />
          </ClientOnly>
        </div>
      </div>

      <div class="panel chart-panel">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-chart-pie" class="w-4 h-4" />
            Citas de hoy
          </h2>
          <span class="panel-tag">{{ kpis.citas_hoy_total }} total</span>
        </div>
        <div class="chart-body">
          <ClientOnly>
            <ApexChart
              v-if="kpis.citas_hoy_total"
              type="donut" height="200" :options="citasChartOptions"
              :series="[kpis.citas_hoy_atendidas, kpis.citas_hoy_pendientes]"
            />
            <p v-else class="empty-hint">Sin citas programadas para hoy.</p>
          </ClientOnly>
        </div>
      </div>
    </section>

    <!-- ============ DASH GRID ============ -->
    <div class="dash-grid">
      <!-- Próximas citas de hoy -->
      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-clipboard-document-list" class="w-4 h-4" />
            Próximas citas de hoy
          </h2>
        </div>
        <div v-if="cargando" class="loading-state">
          <UIcon name="i-heroicons-arrow-path" class="w-5 h-5 animate-spin" />
        </div>
        <ul v-else-if="proximasCitas.length" class="activity-list">
          <li v-for="c in proximasCitas" :key="c.id" class="activity-item">
            <span class="activity-dot">
              <UIcon name="i-heroicons-clock" class="w-3 h-3" />
            </span>
            <div class="activity-body">
              <span class="activity-text">
                <b>{{ c.hora }}</b> · {{ c.paciente }}
              </span>
              <NuxtLink
                v-if="c.estado === 'confirmada' && estados[c.id]?.triaje_registrado"
                class="panel-link"
                :to="link('/app/consulta-externa/atenciones-medicas/' + c.id)"
              >
                Abrir atención →
              </NuxtLink>
              <span v-else class="activity-time">
                {{ c.estado === 'separada' ? 'Pendiente de confirmación' : 'Pendiente de triaje' }}
              </span>
            </div>
          </li>
        </ul>
        <p v-else class="empty-hint">No tienes más citas pendientes por hoy.</p>
      </section>

      <!-- Próximas jornadas -->
      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-calendar-days" class="w-4 h-4" />
            Próximas jornadas
          </h2>
          <NuxtLink :to="link('/app/admision/programacion-medica')" class="panel-link">Ver todas →</NuxtLink>
        </div>
        <div v-if="cargando" class="loading-state">
          <UIcon name="i-heroicons-arrow-path" class="w-5 h-5 animate-spin" />
        </div>
        <ul v-else-if="proximasJornadas.length" class="activity-list">
          <li v-for="p in proximasJornadas" :key="p.id" class="activity-item">
            <span class="activity-dot dot-crear">
              <UIcon name="i-heroicons-sun" class="w-3 h-3" />
            </span>
            <div class="activity-body">
              <span class="activity-text">
                <b>{{ fechaTexto(p.fecha) }}</b> · {{ p.hora_inicio }}–{{ p.hora_fin }}
              </span>
              <span class="activity-time">{{ p.servicio_nombre }}{{ p.especialidad_nombre ? ' · ' + p.especialidad_nombre : '' }}</span>
            </div>
          </li>
        </ul>
        <p v-else class="empty-hint">No tienes jornadas programadas próximamente.</p>
      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
const { api } = useApi()
const { link, gruposVisibles } = useHospitalNav()
const auth = useAuthStore()

const accesos = computed(() => {
  const allowed = new Set(gruposVisibles.value.flatMap(group => group.items.map(item => item.path)))
  return [
    { label: 'Citas por confirmar', path: '/app/consulta-externa/citas-por-confirmar', icon: 'i-heroicons-clock' },
    { label: 'Registrar atenciones', path: '/app/consulta-externa/atenciones-medicas', icon: 'i-heroicons-clipboard-document-check' },
    { label: 'Mis jornadas', path: '/app/admision/programacion-medica', icon: 'i-heroicons-calendar-days' },
    { label: 'Órdenes de laboratorio', path: '/app/laboratorio/ordenes', icon: 'i-heroicons-beaker' },
    { label: 'Recetas', path: '/app/farmacia/recetas', icon: 'i-heroicons-document-text' },
    { label: 'Firma electrónica', path: '/app/firma-electronica/bandeja', icon: 'i-heroicons-pencil-square' },
  ].filter(action => allowed.has(action.path))
})

const ACCENT = '#00a6bc'
const GRIS = '#c7ccd1'

const cargando = ref(false)
const error = ref('')
const ultimaActualizacion = ref('')

interface KpisMedico {
  citas_hoy_total: number
  citas_hoy_pendientes: number
  citas_hoy_atendidas: number
  jornadas_mes: number
  pacientes_semana: number
}
const kpis = reactive<KpisMedico>({
  citas_hoy_total: 0, citas_hoy_pendientes: 0, citas_hoy_atendidas: 0, jornadas_mes: 0, pacientes_semana: 0,
})
const serieSemana = ref<{ label: string; citas: number }[]>([])
const proximasCitas = ref<any[]>([])
const proximasJornadas = ref<any[]>([])
const estados = ref<Record<string, { triaje_registrado: boolean; atencion_estado: string | null }>>({})

const hoyISO = new Date().toISOString().slice(0, 10)
const nombreCorto = computed(() => (auth.user?.name || 'Usuario').replace(/^REQUE SIMULADO,\s*/i, '').split(' ')[0])
const horaActual = new Date().getHours()
const saludo = computed(() => horaActual < 12 ? 'Buenos días' : horaActual < 19 ? 'Buenas tardes' : 'Buenas noches')
const fechaLarga = computed(() => new Date().toLocaleDateString('es-PE', { weekday: 'long', day: '2-digit', month: 'long', year: 'numeric' }))
const fechaTexto = (valor: string) => valor ? valor.slice(0, 10).split('-').reverse().join('/') : '—'

const serieChartOptions = computed(() => ({
  chart: { toolbar: { show: false }, fontFamily: 'inherit', zoom: { enabled: false } },
  colors: [ACCENT],
  stroke: { curve: 'smooth', width: 2.5 },
  fill: { type: 'solid', opacity: 0.06 },
  markers: { size: 4, strokeWidth: 2, strokeColors: '#fff', hover: { size: 6 } },
  dataLabels: { enabled: false },
  legend: { show: false },
  xaxis: {
    categories: serieSemana.value.map(d => d.label),
    labels: { style: { colors: '#8a97a0', fontSize: '11px' } },
    axisBorder: { show: false }, axisTicks: { show: false },
  },
  yaxis: { labels: { style: { colors: '#8a97a0', fontSize: '11px' } }, forceNiceScale: true },
  grid: { borderColor: '#e6ebef', strokeDashArray: 3 },
  tooltip: { theme: 'light', x: { show: true } },
}))

const citasChartOptions = computed(() => ({
  chart: { fontFamily: 'inherit' },
  colors: [ACCENT, GRIS],
  labels: ['Atendidas', 'Pendientes'],
  legend: { position: 'bottom', fontSize: '12px' },
  plotOptions: { pie: { donut: { size: '68%', labels: { show: true, total: { show: true, label: 'Total', color: '#101c24', fontSize: '13px' } } } } },
  stroke: { width: 2, colors: ['#fff'] },
  dataLabels: { enabled: false },
  tooltip: { theme: 'light' },
}))

async function cargar() {
  cargando.value = true
  error.value = ''
  try {
    const [resumen, estadosHoy, programaciones] = await Promise.all([
      api<any>('/app/dashboard/medico'),
      api<any[]>('/app/consulta-externa/estado-citas-medico', { query: { fecha: hoyISO } }).catch(() => []),
      api<any[]>('/app/consulta-externa/programacion-medica').catch(() => []),
    ])
    Object.assign(kpis, resumen.kpis)
    serieSemana.value = resumen.serie_semana
    proximasCitas.value = resumen.proximas_citas
    estados.value = Object.fromEntries(estadosHoy.map((e: any) => [e.cita_id, e]))
    proximasJornadas.value = programaciones
      .filter((p: any) => p.fecha >= hoyISO)
      .sort((a: any, b: any) => a.fecha.localeCompare(b.fecha) || a.hora_inicio.localeCompare(b.hora_inicio))
      .slice(0, 6)
    ultimaActualizacion.value = new Date().toLocaleTimeString('es-PE', { hour: '2-digit', minute: '2-digit' })
  } catch (e: any) {
    error.value = apiErr(e, 'No se pudo cargar tu escritorio')
  } finally {
    cargando.value = false
  }
}

onMounted(cargar)
</script>

<style scoped>
/* Colores y tipografía: heredados de .app-shell (assets/css/hospital-theme.css),
   no se redefinen acá. Mismo lenguaje visual plano que DashboardGeneral.vue. */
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

.workspace-header { display:flex; justify-content:space-between; align-items:center; gap:24px; padding:4px 0 24px; margin-bottom:24px; border-bottom:1px solid var(--line); }
.workspace-section { font-size:12px; color:var(--ink-soft); margin:0 0 6px; }
.dash-title { font-size:24px; line-height:1.3; font-weight:600; color:var(--ink); margin:0; }
.dash-subtitle { font-size:13px; color:var(--ink-soft); margin:8px 0 0; }
.dash-subtitle.cap { text-transform:capitalize; }
.workspace-actions { display:flex; align-items:center; gap:16px; flex-wrap:wrap; }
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
.stats-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }
.stat-card { display: flex; flex-direction: column; gap: 0.375rem; padding: 1.125rem 1.25rem; border-radius: 8px; border: 1px solid var(--line); background: var(--paper); box-shadow: none; transition: transform 0.2s ease, box-shadow 0.2s ease; }
.stat-card:hover { border-color: var(--teal); background: #f9fbfd; }
.stat-top { display: flex; align-items: center; justify-content: space-between; }
.stat-icon { width: 24px; height: 24px; color: var(--ink-soft); border-radius: 12px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.stat-num { font-size: 1.5rem; font-weight: 600; color: var(--ink); line-height: 1.2; letter-spacing: -0.02em; }
.stat-label { font-size: 0.8125rem; color: var(--ink-soft); font-weight: 500; }

/* ============ CHARTS ============ */
.charts-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; align-items: stretch; }
.chart-panel { display: flex; flex-direction: column; min-height: 300px; }
.chart-panel--wide { grid-column: span 2; }
@media (max-width: 900px) { .chart-panel--wide { grid-column: span 1; } }
.chart-body { flex: 1; display: flex; flex-direction: column; justify-content: center; }
.panel-tag { font-size: 0.6875rem; font-weight: 600; color: var(--ink-soft); background: var(--mist); padding: 0.2rem 0.5rem; border-radius: 999px; }
.panel-tag--accent { display: inline-flex; align-items: center; gap: 0.25rem; color: var(--teal); background: var(--teal-soft); }

/* ============ PANELS ============ */
.dash-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; align-items: start; }
.panel { background: var(--paper); border-radius: 8px; border: 1px solid var(--line); padding: 1.25rem; box-shadow: none; min-width: 0; }
.panel-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; }
.panel-title { font-size: 0.9375rem; font-weight: 500; color: var(--ink); margin: 0; display: flex; align-items: center; gap: 0.5rem; }
.panel-link { font-size: 0.75rem; color: var(--teal); text-decoration: none; font-weight: 600; }
.panel-link:hover { text-decoration: underline; }
.loading-state { display: flex; align-items: center; justify-content: center; padding: 1.5rem; }

/* Activity-style lists (próximas citas / jornadas) */
.activity-list { display: flex; flex-direction: column; gap: 0.875rem; list-style: none; margin: 0; padding: 0; }
.activity-item { display: flex; align-items: flex-start; gap: 0.75rem; }
.activity-dot { width: 26px; height: 26px; border-radius: 999px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--teal-soft); color: var(--teal); margin-top: 0.125rem; }
.dot-crear { background: var(--amber-soft); color: var(--amber); }
.activity-body { display: flex; flex-direction: column; min-width: 0; gap: 0.125rem; }
.activity-text { font-size: 0.8125rem; color: var(--ink); line-height: 1.4; }
.activity-text b { font-weight: 600; }
.activity-time { font-size: 0.6875rem; color: var(--ink-soft); }

@media (max-width: 900px) { .dash-grid { grid-template-columns: 1fr; } }
@media (max-width: 640px) {
  .dash-container { padding: 1rem 1rem 2rem; }
  .workspace-header { align-items:flex-start; flex-direction:column; gap:16px; }
  .dash-title { font-size: 1.5rem; }
  .charts-row { grid-template-columns: 1fr; }
  .chart-panel--wide { grid-column: span 1; }
  .chart-panel { min-height: 0; }
  .stats-row { grid-template-columns: 1fr; }
}
</style>
