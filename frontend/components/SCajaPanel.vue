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
        <p class="workspace-section">Panel de caja</p>
        <h2 class="dash-title">{{ saludo }}, {{ nombreCorto }}</h2>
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
    <div class="section-heading"><h2>Resumen del d&iacute;a</h2><span>Datos en vivo</span></div>

    <div v-if="error" class="error-banner">
      <UIcon name="i-heroicons-exclamation-triangle" class="w-4 h-4 shrink-0" />
      {{ error }}
    </div>

    <!-- ============ KPIs ============ -->
    <section class="stats-row">
      <NuxtLink :to="link('/app/caja/mi-caja')" class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-computer-desktop" class="w-5 h-5" />
          </div>
          <span v-if="miTurno" class="stat-badge" :class="{ 'stat-badge--alert': !miTurno }">{{ miTurno ? 'Abierta' : 'Cerrada' }}</span>
        </div>
        <span class="stat-num">{{ cargando ? '—' : (miTurno ? 'Abierta' : 'Sin turno') }}</span>
        <span class="stat-label">Mi turno de caja</span>
        <span class="stat-hint">{{ miTurno ? `${miTurno.caja_nombre} · apertura S/ ${fmtMonto(miTurno.monto_apertura)}` : 'No tienes un turno abierto' }}</span>
      </NuxtLink>
      <NuxtLink :to="link('/app/caja/cobro-por-paciente')" class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-credit-card" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : cobrosHoy.length }}</span>
        <span class="stat-label">Cobros registrados hoy</span>
      </NuxtLink>
      <NuxtLink :to="link('/app/caja/comprobantes-pago')" class="stat-card">
        <div class="stat-top">
          <div class="stat-icon">
            <UIcon name="i-heroicons-banknotes" class="w-5 h-5" />
          </div>
        </div>
        <span class="stat-num">{{ cargando ? '—' : `S/ ${fmtMonto(totalCobradoHoy)}` }}</span>
        <span class="stat-label">Total cobrado hoy</span>
      </NuxtLink>
    </section>

    <!-- ============ PANELES ============ -->
    <div class="dash-grid">
      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-receipt-percent" class="w-4 h-4" />
            &Uacute;ltimos cobros de hoy
          </h2>
          <NuxtLink :to="link('/app/caja/cobro-por-paciente')" class="panel-link">Ver todo →</NuxtLink>
        </div>
        <div v-if="cargando" class="loading-state">
          <UIcon name="i-heroicons-arrow-path" class="w-5 h-5 animate-spin" />
        </div>
        <div v-else-if="cobrosHoy.length" class="table-wrap">
          <table class="flat-table">
            <thead>
              <tr>
                <th>N&uacute;mero</th>
                <th>Paciente</th>
                <th>Forma de pago</th>
                <th>Monto</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="c in cobrosHoy.slice(0, 8)" :key="c.id">
                <td class="mono">{{ c.numero }}</td>
                <td class="strong">{{ c.paciente || '—' }}</td>
                <td>{{ formatFormaPago(c.forma_pago) }}</td>
                <td class="mono">S/ {{ fmtMonto(c.monto) }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <p v-else class="empty-hint">Sin cobros registrados hoy todav&iacute;a.</p>
      </section>

      <section class="panel">
        <div class="panel-header">
          <h2 class="panel-title">
            <UIcon name="i-heroicons-chart-pie" class="w-4 h-4" />
            Por forma de pago
          </h2>
        </div>
        <div v-if="cargando" class="loading-state">
          <UIcon name="i-heroicons-arrow-path" class="w-5 h-5 animate-spin" />
        </div>
        <ul v-else-if="resumenFormaPago.length" class="activity-list">
          <li v-for="r in resumenFormaPago" :key="r.forma_pago" class="activity-item">
            <span class="activity-dot">
              <UIcon name="i-heroicons-banknotes" class="w-3 h-3" />
            </span>
            <div class="activity-body">
              <span class="activity-text">
                <b>{{ formatFormaPago(r.forma_pago) }}</b> · {{ r.cantidad }} cobro{{ r.cantidad === 1 ? '' : 's' }}
              </span>
              <span class="activity-time">S/ {{ fmtMonto(r.total) }}</span>
            </div>
          </li>
        </ul>
        <p v-else class="empty-hint">Sin cobros para desglosar todav&iacute;a.</p>
      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
const { api } = useApi()
const { link, gruposVisibles } = useHospitalNav()
const auth = useAuthStore()

const cargando = ref(false)
const error = ref('')
const ultimaActualizacion = ref('')

interface MiTurno {
  caja_nombre: string | null
  monto_apertura: number
  resumen_formas_pago: { forma_pago: string; total: number; cantidad: number }[]
}
interface Cobro {
  id: string
  numero: string
  paciente: string | null
  forma_pago: string
  monto: number
  estado: string
}

const miTurno = ref<MiTurno | null>(null)
const cobrosHoy = ref<Cobro[]>([])

const accesos = computed(() => {
  const allowed = new Set(gruposVisibles.value.flatMap(group => group.items.map(item => item.path)))
  return [
    { label: 'Mi Caja', path: '/app/caja/mi-caja', icon: 'i-heroicons-computer-desktop' },
    { label: 'Cobro por Paciente', path: '/app/caja/cobro-por-paciente', icon: 'i-heroicons-credit-card' },
    { label: 'Comprobantes de Pago', path: '/app/caja/comprobantes-pago', icon: 'i-heroicons-receipt-percent' },
    { label: 'Cuentas', path: '/app/caja/cuentas', icon: 'i-heroicons-document-text' },
  ].filter(action => allowed.has(action.path))
})

const nombreCorto = computed(() => (auth.user?.name || 'Usuario').split(' ')[0])
const horaActual = new Date().getHours()
const saludo = computed(() => horaActual < 12 ? 'Buenos días' : horaActual < 19 ? 'Buenas tardes' : 'Buenas noches')
const fechaLarga = computed(() => new Date().toLocaleDateString('es-PE', { weekday: 'long', day: '2-digit', month: 'long', year: 'numeric' }))
const fmtMonto = (v: number) => (v ?? 0).toLocaleString('es-PE', { minimumFractionDigits: 2, maximumFractionDigits: 2 })

const FORMAS_PAGO: Record<string, string> = { EFECTIVO: 'Efectivo', TARJETA: 'Tarjeta', TRANSFERENCIA: 'Transferencia', SEGURO: 'Seguro' }
const formatFormaPago = (fp: string) => FORMAS_PAGO[fp] || fp

const totalCobradoHoy = computed(() => cobrosHoy.value.reduce((acc, c) => acc + Number(c.monto || 0), 0))

const resumenFormaPago = computed(() => {
  const mapa = new Map<string, { total: number; cantidad: number }>()
  for (const c of cobrosHoy.value) {
    const actual = mapa.get(c.forma_pago) || { total: 0, cantidad: 0 }
    actual.total += Number(c.monto || 0)
    actual.cantidad += 1
    mapa.set(c.forma_pago, actual)
  }
  return Array.from(mapa.entries()).map(([forma_pago, v]) => ({ forma_pago, ...v })).sort((a, b) => b.total - a.total)
})

async function cargar() {
  cargando.value = true
  error.value = ''
  try {
    const hoyISO = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Lima' }).format(new Date())
    const [turno, cobros] = await Promise.all([
      api<MiTurno | null>('/app/caja/sesiones/mi-turno').catch(() => null),
      api<{ items: Cobro[]; total: number }>('/app/caja/cobros', { query: { fecha: hoyISO, estado: 'registrado', page_size: 100 } }).catch(() => ({ items: [], total: 0 })),
    ])
    miTurno.value = turno
    cobrosHoy.value = cobros.items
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
   no se redefinen acá. Mismo lenguaje visual plano que SMedicoPanel.vue /
   SEnfermeriaPanel.vue / DashboardGeneral.vue. */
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
.stats-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }
.stat-card { display: flex; flex-direction: column; gap: 0.375rem; padding: 1.125rem 1.25rem; border-radius: 8px; border: 1px solid var(--line); background: var(--paper); box-shadow: none; text-decoration: none; transition: transform 0.2s ease, box-shadow 0.2s ease; }
.stat-card:hover { border-color: var(--teal); background: #f9fbfd; }
.stat-top { display: flex; align-items: center; justify-content: space-between; }
.stat-icon { width: 24px; height: 24px; color: var(--ink-soft); border-radius: 12px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.stat-badge { font-size: 0.6875rem; font-weight: 500; color: var(--ink-soft); background: var(--mist); padding: 0.2rem 0.5rem; border-radius: 999px; }
.stat-badge--alert { color: var(--alert); background: var(--alert-soft); }
.stat-num { font-size: 1.5rem; font-weight: 600; color: var(--ink); line-height: 1.2; letter-spacing: -0.02em; }
.stat-label { font-size: 0.8125rem; color: var(--ink-soft); font-weight: 500; }
.stat-hint { font-size: 0.6875rem; color: var(--ink-soft); opacity: 0.85; }

/* ============ PANELS ============ */
.dash-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; align-items: start; }
.panel { background: var(--paper); border-radius: 8px; border: 1px solid var(--line); padding: 1.25rem; box-shadow: none; min-width: 0; }
.panel-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; flex-wrap: wrap; gap: 0.5rem; }
.panel-title { font-size: 0.9375rem; font-weight: 500; color: var(--ink); margin: 0; display: flex; align-items: center; gap: 0.5rem; }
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

/* ============ ACTIVITY (resumen por forma de pago) ============ */
.activity-list { display: flex; flex-direction: column; gap: 0.875rem; list-style: none; margin: 0; padding: 0; }
.activity-item { display: flex; align-items: flex-start; gap: 0.75rem; }
.activity-dot { width: 26px; height: 26px; border-radius: 999px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--teal-soft); color: var(--teal); margin-top: 0.125rem; }
.activity-body { display: flex; flex-direction: column; min-width: 0; gap: 0.125rem; }
.activity-text { font-size: 0.8125rem; color: var(--ink); line-height: 1.4; }
.activity-text b { font-weight: 600; }
.activity-time { font-size: 0.6875rem; color: var(--ink-soft); }

@media (max-width: 900px) { .dash-grid { grid-template-columns: 1fr; } }
@media (max-width: 640px) {
  .dash-container { padding: 1rem 1rem 2rem; }
  .workspace-header { align-items:flex-start; flex-direction:column; gap:16px; }
  .dash-title { font-size: 1.5rem; }
  .stats-row { grid-template-columns: 1fr; }
}
</style>
