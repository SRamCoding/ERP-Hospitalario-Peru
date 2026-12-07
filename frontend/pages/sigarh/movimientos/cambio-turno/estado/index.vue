<script setup lang="ts">
definePageMeta({ layout: 'sigarh', middleware: ['auth'] })
const { api } = useApi()
const route = useRoute()
const tenantId = computed(() => route.query.tenant as string || '')
interface Item {
  id: string; numero_documento: string | null
  solicitante_nombre: string | null; aceptante_nombre: string | null
  fecha_original: string; fecha_reemplazo: string
  servicio_nombre: string | null; estado: string
  revisado_por: string | null; motivo_rechazo: string | null; created_at: string
}
const items = ref<Item[]>([])
const total = ref(0)
const loading = ref(true)
const loadingMas = ref(false)
const error = ref('')
const fEstado = ref('')
const rechazando = ref<Item | null>(null)
const motivoRechazo = ref('')
const procesando = ref('')
const PAGE_SIZE = 50

const EST: Record<string, { t: string; c: string }> = {
  pendiente: { t: 'Pendiente', c: 'badge--warning' },
  aprobado: { t: 'Aprobado', c: 'badge--ok' },
  rechazado: { t: 'Rechazado', c: 'badge--danger' },
}
// Conteos del SERVIDOR sobre TODO el conjunto filtrado, no solo `items`
// (la pagina cargada) -- misma correccion ya aplicada a vacaciones/licencias.
interface Resumen { pendiente: number; aprobado: number; rechazado: number; total: number }
const resumen = ref<Resumen | null>(null)
const resumenLoading = ref(true)
const resumenError = ref('')
let resumenVersion = 0
const cargarResumen = async () => {
  const version = ++resumenVersion
  resumen.value = null
  resumenLoading.value = true
  resumenError.value = ''
  try {
    const data = await api<Resumen>('/sigarh/movimientos/cambio-turno/resumen')
    if (version === resumenVersion) resumen.value = data
  } catch (e: any) {
    if (version === resumenVersion) resumenError.value = apiErr(e, 'No se pudo cargar el resumen')
  } finally {
    if (version === resumenVersion) resumenLoading.value = false
  }
}
onBeforeUnmount(() => { ++resumenVersion })

const filtros = () => {
  const q = new URLSearchParams()
  if (fEstado.value) q.set('estado', fEstado.value)
  return q
}
// Version compartida por cargar()/cargarMas(): sin esto, cambiar el filtro
// mientras una peticion anterior seguia en vuelo podia dejar que esa
// respuesta vieja llegara DESPUES y pisara los resultados del filtro nuevo
// (o le agregara una pagina que ya no corresponde) -- mismo problema que
// cargarResumen() ya resolvia con resumenVersion, pero aca faltaba.
let listVersion = 0
const cargar = async () => {
  const version = ++listVersion
  // Una nueva llamada a cargar() invalida cualquier cargarMas() en
  // vuelo (via listVersion), pero esa version vieja nunca vuelve a
  // tocar loadingMas -- sin esto, "Cargar mas" quedaba deshabilitado
  // o en estado de carga para siempre tras cambiar de filtro mientras
  // una pagina siguiente todavia estaba en camino.
  loading.value = true; error.value = ''; loadingMas.value = false
  const q = filtros()
  q.set('limit', String(PAGE_SIZE)); q.set('offset', '0')
  try {
    const r = await api<{ items: Item[]; total: number }>(`/sigarh/movimientos/cambio-turno?${q}`)
    if (version === listVersion) { items.value = r.items; total.value = r.total }
  }
  catch (e: any) { if (version === listVersion) error.value = apiErr(e, 'Error de conexión') }
  finally { if (version === listVersion) loading.value = false }
}
const cargarMas = async () => {
  const version = listVersion
  loadingMas.value = true
  const q = filtros()
  q.set('limit', String(PAGE_SIZE)); q.set('offset', String(items.value.length))
  try {
    const r = await api<{ items: Item[]; total: number }>(`/sigarh/movimientos/cambio-turno?${q}`)
    if (version === listVersion) { items.value.push(...r.items); total.value = r.total }
  }
  catch (e: any) { if (version === listVersion) error.value = apiErr(e, 'No se pudo cargar más') }
  finally { if (version === listVersion) loadingMas.value = false }
}
const aprobar = async (it: Item) => {
  procesando.value = it.id
  try { const d = await api<any>(`/sigarh/movimientos/cambio-turno/${it.id}/aprobar`, { method: 'POST', body: {} }); Object.assign(it, d); await cargarResumen() }
  catch (e: any) { error.value = apiErr(e, 'No se pudo aprobar') }
  finally { procesando.value = '' }
}
const confirmarRechazo = async () => {
  if (!rechazando.value || !motivoRechazo.value.trim()) return
  procesando.value = rechazando.value.id
  try {
    const d = await api<any>(`/sigarh/movimientos/cambio-turno/${rechazando.value.id}/rechazar`, { method: 'POST', body: { motivo_rechazo: motivoRechazo.value } })
    Object.assign(rechazando.value, d)
    rechazando.value = null; motivoRechazo.value = ''
    await cargarResumen()
  } catch (e: any) { error.value = apiErr(e, 'No se pudo rechazar') }
  finally { procesando.value = '' }
}
watch(fEstado, cargar)
onMounted(async () => { await Promise.all([cargar(), cargarResumen()]) })
const fmt = (s: string | null) => s ? new Date(s + 'T00:00:00').toLocaleDateString('es-PE', { day: '2-digit', month: '2-digit', year: '2-digit' }) : '—'
const fmtDT = (s: string) => s ? new Date(s).toLocaleDateString('es-PE', { day: '2-digit', month: '2-digit', year: '2-digit' }) : '—'
</script>

<template>
  <div class="sigarh-index-container">
    <div class="sigarh-page-header">
      <div class="sigarh-header-left">
        <div class="sigarh-header-icon" style="background: var(--purple-soft)"><UIcon name="i-heroicons-arrows-right-left" class="w-5 h-5" style="color: var(--purple)" /></div>
        <div><h1 class="page-title">Estado de Cambios de Turno</h1><p class="page-subtitle">Revisa y decide las solicitudes de intercambio</p></div>
      </div>
      <NuxtLink :to="`/sigarh/movimientos/cambio-turno/tramitar?tenant=${tenantId}`" class="btn-primary"><UIcon name="i-heroicons-plus" class="w-4 h-4" /> Tramitar</NuxtLink>
    </div>

    <div class="sigarh-stats-grid" :aria-busy="resumenLoading">
      <div class="sigarh-stat-card" style="border-left-color: var(--purple)">
        <div class="sigarh-stat-icon" style="background: var(--purple-soft)"><UIcon name="i-heroicons-arrows-right-left" class="w-5 h-5" style="color: var(--purple)" /></div>
        <div><div class="sigarh-stat-value">{{ total }}</div><div class="sigarh-stat-label">Total</div></div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--amber)">
        <div class="sigarh-stat-icon" style="background: var(--amber-soft)"><UIcon name="i-heroicons-clock" class="w-5 h-5" style="color: var(--amber)" /></div>
        <div><div class="sigarh-stat-value">{{ resumenLoading ? '…' : (resumen?.pendiente ?? '—') }}</div><div class="sigarh-stat-label">Pendientes</div></div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--green)">
        <div class="sigarh-stat-icon" style="background: var(--green-soft)"><UIcon name="i-heroicons-check-circle" class="w-5 h-5" style="color: var(--green)" /></div>
        <div><div class="sigarh-stat-value">{{ resumenLoading ? '…' : (resumen?.aprobado ?? '—') }}</div><div class="sigarh-stat-label">Aprobados</div></div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--alert)">
        <div class="sigarh-stat-icon" style="background: var(--alert-soft, #fde8e8)"><UIcon name="i-heroicons-x-circle" class="w-5 h-5" style="color: var(--alert)" /></div>
        <div><div class="sigarh-stat-value">{{ resumenLoading ? '…' : (resumen?.rechazado ?? '—') }}</div><div class="sigarh-stat-label">Rechazados</div></div>
      </div>
    </div>

    <div v-if="resumenError" role="alert" class="mb-4 flex items-center gap-3 text-sm text-red-600">
      <span>Resumen no disponible. {{ resumenError }}</span>
      <button type="button" class="underline" @click="cargarResumen">Reintentar</button>
    </div>
    <p v-else-if="resumenLoading" role="status" class="mb-4 text-sm">Cargando resumen…</p>

    <div class="sigarh-table-container">
      <div class="sigarh-filter-bar">
        <div class="sigarh-filter-left">
          <div class="sigarh-filter-group">
            <button @click="fEstado = ''" class="sigarh-filter-btn" :class="{ active: fEstado === '' }">Todos</button>
            <button @click="fEstado = 'pendiente'" class="sigarh-filter-btn" :class="{ active: fEstado === 'pendiente' }">Pendientes</button>
            <button @click="fEstado = 'aprobado'" class="sigarh-filter-btn" :class="{ active: fEstado === 'aprobado' }">Aprobados</button>
            <button @click="fEstado = 'rechazado'" class="sigarh-filter-btn" :class="{ active: fEstado === 'rechazado' }">Rechazados</button>
          </div>
        </div>
        <span class="sigarh-result-count">{{ total }} resultados</span>
      </div>

      <div v-if="loading" class="sigarh-table-state"><UIcon name="i-heroicons-arrow-path" class="w-8 h-8 animate-spin" style="color: var(--purple)" /></div>
      <div v-else-if="error" class="sigarh-table-state"><UIcon name="i-heroicons-exclamation-triangle" class="w-8 h-8" style="color: var(--alert)" /><p style="color: var(--alert)">{{ error }}</p><button @click="cargar" class="btn-outline">Reintentar</button></div>
      <div v-else-if="!items.length" class="sigarh-table-state"><UIcon name="i-heroicons-arrows-right-left" class="w-12 h-12" style="color: var(--ink-soft); opacity: .4" /><p style="color: var(--ink-soft)">Sin solicitudes</p></div>

      <div v-else class="sigarh-table-responsive">
        <table class="sigarh-table">
          <thead><tr>
            <th style="width: 10%">Documento</th><th style="width: 10%">Solicitud</th><th style="width: 18%">Solicitante</th>
            <th style="width: 18%">Aceptante</th><th style="width: 11%">F. original</th><th style="width: 11%">F. reemplazo</th>
            <th style="width: 9%">Estado</th><th style="width: 13%; text-align: right">Acciones</th>
          </tr></thead>
          <tbody>
            <tr v-for="it in items" :key="it.id">
              <td style="font-size: 0.8125rem; color: var(--ink-soft)">{{ it.numero_documento || '—' }}</td>
              <td class="font-mono-data" style="font-size: 0.8125rem; color: var(--ink-soft)">{{ fmtDT(it.created_at) }}</td>
              <td><span class="sigarh-item-name">{{ it.solicitante_nombre || '—' }}</span></td>
              <td><span class="sigarh-item-name">{{ it.aceptante_nombre || '—' }}</span></td>
              <td class="font-mono-data" style="font-size: 0.8125rem">{{ fmt(it.fecha_original) }}</td>
              <td class="font-mono-data" style="font-size: 0.8125rem">{{ fmt(it.fecha_reemplazo) }}</td>
              <td><span class="badge" :class="(EST[it.estado] || {}).c || 'badge--neutral'">{{ (EST[it.estado] || {}).t || it.estado }}</span></td>
              <td style="text-align: right">
                <div class="sigarh-actions" v-if="it.estado === 'pendiente'">
                  <button class="sigarh-action-btn" title="Aprobar" :disabled="procesando === it.id" @click="aprobar(it)"><UIcon name="i-heroicons-check-circle" class="w-4 h-4" style="color: var(--green)" /></button>
                  <button class="sigarh-action-btn danger" title="Rechazar" @click="rechazando = it; motivoRechazo = ''"><UIcon name="i-heroicons-x-circle" class="w-4 h-4" style="color: var(--alert)" /></button>
                </div>
                <span v-else-if="it.revisado_por" class="field-hint" style="margin: 0">por {{ it.revisado_por }}</span>
              </td>
            </tr>
          </tbody>
        </table>
        <div class="sigarh-table-footer">
          Mostrando <strong>{{ items.length }}</strong> de <strong>{{ total }}</strong> solicitudes
          <button v-if="items.length < total" class="btn-outline" style="margin-left: 0.75rem" :disabled="loadingMas" @click="cargarMas">
            <UIcon v-if="loadingMas" name="i-heroicons-arrow-path" class="w-3.5 h-3.5 animate-spin" />
            <span>Cargar más</span>
          </button>
        </div>
      </div>
    </div>

    <div v-if="rechazando" class="sigarh-modal-overlay" @click.self="rechazando = null">
      <div class="sigarh-modal" style="max-width: 420px">
        <h3 style="font-weight: 700; margin: 0 0 0.75rem">Rechazar cambio de turno</h3>
        <p style="font-size: 0.875rem; color: var(--ink-soft); margin: 0 0 0.5rem">{{ rechazando.solicitante_nombre }} ⇄ {{ rechazando.aceptante_nombre }}</p>
        <textarea v-model="motivoRechazo" class="input-clinical" rows="3" maxlength="500" placeholder="Motivo del rechazo (requerido)" style="padding-left: 0.75rem" />
        <div style="text-align: right; margin-top: 1rem; display: flex; gap: 0.5rem; justify-content: flex-end">
          <button class="btn-outline" @click="rechazando = null">Cancelar</button>
          <button class="btn-primary" :disabled="!motivoRechazo.trim() || !!procesando" style="background: var(--alert)" @click="confirmarRechazo">Rechazar</button>
        </div>
      </div>
    </div>
  </div>
</template>
