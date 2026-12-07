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
        <p class="workspace-section">Panel de imagenolog&iacute;a</p>
        <h2 class="dash-title">{{ saludo }}, {{ nombreCorto }}</h2>
        <p class="dash-subtitle cap">{{ fechaLarga }}</p>
      </div>
      <div class="workspace-actions">
        <span class="update-time" role="status">{{ estadoActualizacion }}</span>
        <button class="btn-secondary" :disabled="cargando" @click="cargar">
          <UIcon name="i-heroicons-arrow-path" class="w-4 h-4" :class="{ 'animate-spin': cargando }" />
          Actualizar
        </button>
      </div>
    </header>
    <div class="section-heading"><h2>Flujo de estudios</h2><span>Datos en vivo</span></div>

    <div v-if="error" class="error-banner">
      <UIcon name="i-heroicons-exclamation-triangle" class="w-4 h-4 shrink-0" />
      {{ error }}
    </div>

    <!-- ============ KPIs ============ -->
    <section class="stats-row">
      <NuxtLink :to="link('/app/imagenes/atenciones')" class="stat-card">
        <div class="stat-top">
          <div class="stat-icon"><UIcon name="i-heroicons-inbox-arrow-down" class="w-5 h-5" /></div>
          <span v-if="pendientesTotal" class="stat-badge stat-badge--alert">Por agendar</span>
        </div>
        <span class="stat-num">{{ cargando ? '—' : pendientesTotal }}</span>
        <span class="stat-label">&Oacute;rdenes por atender</span>
      </NuxtLink>
      <NuxtLink :to="link('/app/imagenes/atenciones')" class="stat-card">
        <div class="stat-top"><div class="stat-icon"><UIcon name="i-heroicons-calendar-days" class="w-5 h-5" /></div></div>
        <span class="stat-num">{{ cargando ? '—' : agendadosTotal }}</span>
        <span class="stat-label">Agendados (por tomar)</span>
      </NuxtLink>
      <NuxtLink :to="link('/app/imagenes/atenciones')" class="stat-card">
        <div class="stat-top"><div class="stat-icon"><UIcon name="i-heroicons-camera" class="w-5 h-5" /></div></div>
        <span class="stat-num">{{ cargando ? '—' : enProcesoTotal }}</span>
        <span class="stat-label">Tomados, por informar</span>
      </NuxtLink>
      <NuxtLink :to="link('/app/imagenes/reimpresiones')" class="stat-card">
        <div class="stat-top"><div class="stat-icon"><UIcon name="i-heroicons-document-check" class="w-5 h-5" /></div></div>
        <span class="stat-num">{{ cargando ? '—' : informadosTotal }}</span>
        <span class="stat-label">Informes validados</span>
      </NuxtLink>
    </section>

    <!-- ============ PANELES ============ -->
    <div class="dash-grid">
      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-inbox-arrow-down" class="w-4 h-4" />
            &Oacute;rdenes por atender
          </h2>
          <NuxtLink :to="link('/app/imagenes/atenciones')" class="panel-link">Ir a agendar →</NuxtLink>
        </div>
        <div v-if="cargando" class="loading-state"><UIcon name="i-heroicons-arrow-path" class="w-5 h-5 animate-spin" /></div>
        <div v-else-if="pendientes.length" class="table-wrap">
          <table class="flat-table">
            <thead><tr><th>Paciente</th><th>Estudio</th><th>Solicita</th></tr></thead>
            <tbody>
              <tr v-for="o in pendientes" :key="o.id">
                <td class="strong">{{ o.paciente }}<small class="sub">{{ o.numero_orden }}</small></td>
                <td><span v-for="e in o.estudios" :key="e.nombre" class="study">{{ e.nombre }}</span></td>
                <td>{{ o.medico || '—' }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <p v-else class="empty-hint">No hay &oacute;rdenes pendientes.</p>
      </section>

      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-camera" class="w-4 h-4" />
            Por informar
          </h2>
          <NuxtLink :to="link('/app/imagenes/atenciones')" class="panel-link">Ver todo →</NuxtLink>
        </div>
        <div v-if="cargando" class="loading-state"><UIcon name="i-heroicons-arrow-path" class="w-5 h-5 animate-spin" /></div>
        <ul v-else-if="enProceso.length" class="activity-list">
          <li v-for="m in enProceso" :key="m.id" class="activity-item">
            <span class="activity-dot activity-dot--proceso"><UIcon name="i-heroicons-camera" class="w-3 h-3" /></span>
            <NuxtLink :to="link('/app/imagenes/atenciones/' + m.id)" class="activity-body activity-link">
              <span class="activity-text"><b>{{ m.numero }}</b> · {{ m.paciente || '—' }}</span>
              <span class="activity-time">Estudio tomado, falta el informe</span>
            </NuxtLink>
          </li>
        </ul>
        <p v-else class="empty-hint">No hay estudios pendientes de informe.</p>
      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Pagina { items: any[]; total: number }

const { api } = useApi()
const { link, gruposVisibles } = useHospitalNav()
const auth = useAuthStore()

const cargando = ref(false)
const error = ref('')
const ultimaActualizacion = ref('')
const pendientes = ref<any[]>([])
const pendientesTotal = ref(0)
const agendadosTotal = ref(0)
const enProceso = ref<any[]>([])
const enProcesoTotal = ref(0)
const informadosTotal = ref(0)

const accesos = computed(() => {
  const allowed = new Set(gruposVisibles.value.flatMap(group => group.items.map(item => item.path)))
  return [
    { label: 'Atenciones', path: '/app/imagenes/atenciones', icon: 'i-heroicons-photo' },
    { label: 'Tickets', path: '/app/imagenes/tickets', icon: 'i-heroicons-ticket' },
    { label: 'Hospitalizados', path: '/app/imagenes/hospitalizados', icon: 'i-heroicons-building-office-2' },
    { label: 'Reimpresiones', path: '/app/imagenes/reimpresiones', icon: 'i-heroicons-printer' },
  ].filter(action => allowed.has(action.path))
})

// Empleado.nombre_completo llega como "APELLIDOS, NOMBRES": se saluda por el primer nombre.
const nombreCorto = computed(() => {
  const nombre = auth.user?.name || 'Usuario'
  const primero = (nombre.includes(',') ? nombre.split(',')[1] : nombre).trim().split(' ')[0] || 'Usuario'
  return primero.charAt(0).toUpperCase() + primero.slice(1).toLowerCase()
})
const horaActual = new Date().getHours()
const saludo = computed(() => horaActual < 12 ? 'Buenos días' : horaActual < 19 ? 'Buenas tardes' : 'Buenas noches')
const fechaLarga = computed(() => new Date().toLocaleDateString('es-PE', { weekday: 'long', day: '2-digit', month: 'long', year: 'numeric' }))
const estadoActualizacion = computed(() => cargando.value ? 'Actualizando...' : ultimaActualizacion.value ? 'Actualizado ' + ultimaActualizacion.value : 'Sin actualizar')

async function cargar() {
  cargando.value = true
  error.value = ''
  const vacio: Pagina = { items: [], total: 0 }
  try {
    const [ord, age, pro, inf] = await Promise.all([
      api<Pagina>('/app/imagenes/ordenes', { query: { estado: 'pendiente', page_size: 8 } }),
      api<Pagina>('/app/imagenes/movimientos', { query: { estado: 'agendado', page_size: 1 } }).catch(() => vacio),
      api<Pagina>('/app/imagenes/movimientos', { query: { estado: 'en_proceso', page_size: 8 } }).catch(() => vacio),
      api<Pagina>('/app/imagenes/movimientos', { query: { estado: 'atendido', page_size: 1 } }).catch(() => vacio),
    ])
    pendientes.value = ord.items
    pendientesTotal.value = ord.total
    agendadosTotal.value = age.total
    enProceso.value = pro.items
    enProcesoTotal.value = pro.total
    informadosTotal.value = inf.total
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
/* Mismo lenguaje visual plano que SLaboratorioPanel / SFarmaciaPanel / SCajaPanel. */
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
.btn-mini { display:inline-flex; align-items:center; gap:6px; border:1px solid var(--teal); background:var(--paper); color:var(--teal); border-radius:6px; padding:5px 10px; font-size:12px; font-weight:500; cursor:pointer; white-space:nowrap; }
.btn-mini:hover { background:var(--teal-soft); }
.section-heading { display:flex; justify-content:space-between; gap:12px; align-items:center; margin-bottom:12px; }
.section-heading h2 { font-size:14px; font-weight:500; margin:0; }
.section-heading span { color:var(--ink-soft); font-size:12px; }
a:focus-visible, button:focus-visible { outline:2px solid var(--teal); outline-offset:3px; }

.error-banner { display: flex; align-items: center; gap: 0.75rem; padding: 0.75rem 1rem; border-radius: 10px; background: var(--alert-soft); color: var(--alert); font-size: 0.875rem; margin-bottom: 1.5rem; }
.empty-hint { color: var(--ink-soft); font-size: 0.875rem; padding: 1rem 0; }

.stats-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }
.stat-card { display: flex; flex-direction: column; gap: 0.375rem; padding: 1.125rem 1.25rem; border-radius: 8px; border: 1px solid var(--line); background: var(--paper); text-decoration: none; transition: transform 0.2s ease, box-shadow 0.2s ease; }
.stat-card:not(.stat-card--static):hover { border-color: var(--teal); background: #f9fbfd; }
.stat-top { display: flex; align-items: center; justify-content: space-between; }
.stat-icon { width: 24px; height: 24px; color: var(--ink-soft); display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.stat-badge { font-size: 0.6875rem; font-weight: 500; color: var(--ink-soft); background: var(--mist); padding: 0.2rem 0.5rem; border-radius: 999px; }
.stat-badge--alert { color: var(--alert); background: var(--alert-soft); }
.stat-num { font-size: 1.5rem; font-weight: 600; color: var(--ink); line-height: 1.2; letter-spacing: -0.02em; }
.stat-label { font-size: 0.8125rem; color: var(--ink-soft); font-weight: 500; }
.progress { height: 6px; border-radius: 999px; background: var(--mist); overflow: hidden; margin-top: 0.25rem; }
.progress span { display: block; height: 100%; background: var(--teal); border-radius: 999px; transition: width 0.4s ease; }

.dash-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; align-items: start; }
.panel { background: var(--paper); border-radius: 8px; border: 1px solid var(--line); padding: 1.25rem; min-width: 0; }
.panel-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; flex-wrap: wrap; gap: 0.5rem; }
.panel-title { font-size: 0.9375rem; font-weight: 500; color: var(--ink); margin: 0; display: flex; align-items: center; gap: 0.5rem; }
.panel-link { font-size: 0.75rem; color: var(--teal); text-decoration: none; font-weight: 600; }
.panel-link:hover { text-decoration: underline; }
.loading-state { display: flex; align-items: center; justify-content: center; padding: 1.5rem; }

.table-wrap { overflow-x: auto; }
.flat-table { width: 100%; border-collapse: collapse; text-align: left; }
.flat-table thead th { font-size: 0.75rem; font-weight: 600; color: var(--ink-soft); padding: 0.5rem 0.75rem; border-bottom: 1px solid var(--line); background: var(--mist); }
.flat-table tbody td { padding: 0.625rem 0.75rem; font-size: 0.8125rem; color: var(--ink); border-bottom: 1px solid var(--line); }
.flat-table tbody tr:last-child td { border-bottom: none; }
.flat-table .mono { font-variant-numeric: tabular-nums; }
.flat-table .strong { font-weight: 600; }
.flat-table .right { text-align: right; }

.activity-list { display: flex; flex-direction: column; gap: 0.875rem; list-style: none; margin: 0; padding: 0; }
.activity-item { display: flex; align-items: flex-start; gap: 0.75rem; }
.activity-dot { width: 26px; height: 26px; border-radius: 999px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--green-soft); color: var(--green); margin-top: 0.125rem; }
.activity-body { display: flex; flex-direction: column; min-width: 0; gap: 0.125rem; }
.activity-btn { background: none; border: 0; padding: 0; text-align: left; cursor: pointer; }
.activity-btn:hover .activity-text { color: var(--teal); }
.activity-text { font-size: 0.8125rem; color: var(--ink); line-height: 1.4; }
.activity-text b { font-weight: 600; }
.activity-time { font-size: 0.6875rem; color: var(--teal); }

@media (max-width: 900px) { .dash-grid { grid-template-columns: 1fr; } }
@media (max-width: 640px) {
  .dash-container { padding: 1rem 1rem 2rem; }
  .workspace-header { align-items:flex-start; flex-direction:column; gap:16px; }
  .stats-row { grid-template-columns: 1fr; }
}
</style>

<style scoped>
.sub { display: block; font-weight: 400; font-size: 0.6875rem; color: var(--ink-soft); }
.study { display: inline-block; margin: 0 0.25rem 0.25rem 0; padding: 0.125rem 0.5rem; border-radius: 999px; background: var(--teal-soft); color: var(--ink); font-size: 0.75rem; }
.activity-link { text-decoration: none; }
.activity-link:hover .activity-text { color: var(--teal); }
.activity-dot--proceso { background: var(--purple-soft); color: var(--purple); }
.activity-time { color: var(--ink-soft); }
</style>
