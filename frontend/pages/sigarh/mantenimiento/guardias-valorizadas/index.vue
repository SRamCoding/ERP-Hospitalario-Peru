<template>
  <div class="sigarh-index-container">
    <div class="sigarh-page-header">
      <div class="sigarh-header-left">
        <div class="sigarh-header-icon" style="background: var(--amber-soft)">
          <UIcon name="i-heroicons-currency-dollar" class="w-5 h-5" style="color: var(--amber)" />
        </div>
        <div>
          <h1 class="page-title">Guardias Valorizadas</h1>
          <p class="page-subtitle">Tarifas por modalidad y nivel del trabajador · D.S. 232-2017-EF</p>
        </div>
      </div>
      <NuxtLink :to="`/sigarh/mantenimiento/guardias-valorizadas/create?tenant=${tenantId}`" class="btn-primary">
        <UIcon name="i-heroicons-plus" class="w-4 h-4" /> Nueva Guardia
      </NuxtLink>
    </div>
    <div class="sigarh-stats-grid">
      <div class="sigarh-stat-card" style="border-left-color: var(--amber)">
        <div class="sigarh-stat-icon" style="background: var(--amber-soft)"><UIcon name="i-heroicons-currency-dollar" class="w-5 h-5" style="color: var(--amber)" /></div>
        <div><div class="sigarh-stat-value">{{ total }}</div><div class="sigarh-stat-label">Total</div></div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--green)">
        <div class="sigarh-stat-icon" style="background: var(--green-soft)"><UIcon name="i-heroicons-check-circle" class="w-5 h-5" style="color: var(--green)" /></div>
        <div><div class="sigarh-stat-value">{{ totalActivas }}</div><div class="sigarh-stat-label">Activas</div></div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--alert)">
        <div class="sigarh-stat-icon" style="background: var(--alert-soft)"><UIcon name="i-heroicons-x-circle" class="w-5 h-5" style="color: var(--alert)" /></div>
        <div><div class="sigarh-stat-value">{{ totalInactivas }}</div><div class="sigarh-stat-label">Inactivas</div></div>
      </div>
    </div>
    <p class="text-sm text-slate-500 mb-4">Consulta los importes publicados en los artículos 3–5 del decreto.
      <a href="https://cdn.www.gob.pe/uploads/document/file/6792759/5883027-r-j-n-000280-2022-mp-fn-jn-imlcf.pdf" target="_blank" rel="noopener noreferrer" class="underline">Ver tablas en publicación estatal</a>.
      El detalle del rol muestra la estimación por empleado, fecha y horario. RR. HH. debe validar el derecho y la ejecución antes de pagar.
    </p>
    <div class="sigarh-table-container">
      <div class="sigarh-filter-bar">
        <div class="sigarh-filter-left">
          <div class="sigarh-search-wrapper">
            <UIcon name="i-heroicons-magnifying-glass" class="sigarh-search-icon" />
            <input v-model="search" type="text" placeholder="Buscar modalidad, grupo o nivel..." class="sigarh-search-input" />
          </div>
          <div class="sigarh-filter-group">
            <button @click="filtro = 'all'" class="sigarh-filter-btn" :class="{ active: filtro === 'all' }">Todos <span class="sigarh-filter-count">{{ total }}</span></button>
            <button @click="filtro = 'active'" class="sigarh-filter-btn" :class="{ active: filtro === 'active' }">Activas <span class="sigarh-filter-count">{{ totalActivas }}</span></button>
            <button @click="filtro = 'inactive'" class="sigarh-filter-btn" :class="{ active: filtro === 'inactive' }">Inactivas <span class="sigarh-filter-count">{{ totalInactivas }}</span></button>
          </div>
        </div>
        <span class="sigarh-result-count">{{ total }} resultados</span>
      </div>
      <div v-if="loading" class="sigarh-table-state">
        <UIcon name="i-heroicons-arrow-path" class="w-8 h-8 animate-spin" style="color: var(--amber)" />
        <p style="color: var(--ink-soft)">Cargando...</p>
      </div>
      <div v-else-if="error" class="sigarh-table-state">
        <UIcon name="i-heroicons-exclamation-triangle" class="w-8 h-8" style="color: var(--alert)" />
        <p style="color: var(--alert)">{{ error }}</p>
        <button class="btn-outline" @click="cargar()">Reintentar</button>
      </div>
      <div v-else-if="!items.length" class="sigarh-table-state">
        <UIcon name="i-heroicons-currency-dollar" class="w-12 h-12" style="color: var(--ink-soft); opacity: 0.4" />
        <p style="font-weight: 600; color: var(--ink); margin: 0">Sin guardias registradas</p>
      </div>
      <div v-else class="sigarh-table-responsive">
        <table class="sigarh-table">
          <thead><tr>
            <th style="width:25%">Tipo de Guardia</th>
            <th style="width:20%">Grupo Ocupacional</th>
            <th style="width:20%">Nivel Remunerativo</th>
            <th style="width:15%">Valor</th>
            <th>Vigencia</th>
            <th style="width:10%">Estado</th>
            <th style="width:10%;text-align:right">Acciones</th>
          </tr></thead>
          <tbody>
            <tr v-for="item in items" :key="item.id">
              <td>
                <div class="sigarh-item-cell">
                  <div class="sigarh-item-icon" style="background: var(--amber-soft)"><UIcon name="i-heroicons-currency-dollar" class="w-4 h-4" style="color: var(--amber)" /></div>
                  <span class="sigarh-item-name">{{ item.tipo_guardia_nombre || '-' }}</span>
                </div>
              </td>
              <td style="color: var(--ink-soft); font-size: 0.8125rem">{{ item.grupo_ocupacional_nombre || '-' }}</td>
              <td style="color: var(--ink-soft); font-size: 0.8125rem">{{ item.nivel_remunerativo_nombre || '-' }}</td>
              <td><span class="sigarh-code-badge">S/ {{ item.valor?.toFixed(2) }}</span></td>
              <td class="text-xs">{{ item.vigencia_desde || 'Sin fecha' }}<br>{{ item.vigencia_hasta || 'Sin fecha de cierre' }}</td>
              <td><span class="badge" :class="item.is_active ? 'badge--ok' : 'badge--neutral'">{{ item.is_active ? 'Activo' : 'Inactivo' }}</span></td>
              <td style="text-align:right">
                <div class="sigarh-actions">
                  <NuxtLink :to="`/sigarh/mantenimiento/guardias-valorizadas/${item.id}?tenant=${tenantId}`" class="sigarh-action-btn" title="Consultar tarifa"><UIcon name="i-heroicons-eye" class="w-4 h-4" style="color:var(--teal)" /></NuxtLink>
                  <button v-if="!item.vigencia_desde || item.vigencia_desde > hoy" class="sigarh-action-btn danger" @click="confirmarEliminar(item)"><UIcon name="i-heroicons-trash" class="w-4 h-4" style="color:var(--alert)" /></button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
        <div class="sigarh-table-footer">
          Mostrando <strong>{{ items.length }}</strong> de <strong>{{ total }}</strong> tarifas
          <button v-if="items.length < total" class="btn-outline" style="margin-left: 0.75rem" :disabled="loadingMas" @click="cargarMas">
            <UIcon v-if="loadingMas" name="i-heroicons-arrow-path" class="w-3.5 h-3.5 animate-spin" />
            <span v-else>Cargar más</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
<script setup lang="ts">
const { confirmar } = useConfirmar()
definePageMeta({ layout: 'sigarh', middleware: ['auth'] })
interface Item { id: string; tipo_guardia_nombre: string | null; grupo_ocupacional_nombre: string | null; nivel_remunerativo_nombre: string | null; valor: number; is_active: boolean; vigencia_desde: string | null; vigencia_hasta: string | null }
const { api } = useApi()
const route = useRoute()
const tenantId = computed(() => route.query.tenant as string || '')
const items = ref<Item[]>([])
const total = ref(0)
const totalActivas = ref(0)
const totalInactivas = ref(0)
const loading = ref(true)
const loadingMas = ref(false)
const error = ref('')
const search = ref('')
const filtro = ref<'all' | 'active' | 'inactive'>('all')
const hoy = new Date().toLocaleDateString('en-CA', { timeZone: 'America/Lima' })
const PAGE_SIZE = 50
let requestVersion = 0
let debounceId: ReturnType<typeof setTimeout> | undefined

function qs(offset: number) {
  const p = new URLSearchParams({ limit: String(PAGE_SIZE), offset: String(offset) })
  if (search.value.trim()) p.set('q', search.value.trim())
  if (filtro.value === 'active') p.set('is_active', 'true')
  else if (filtro.value === 'inactive') p.set('is_active', 'false')
  return p.toString()
}

async function cargar(offset = 0) {
  if (offset > 0 && (loading.value || loadingMas.value)) return
  const version = ++requestVersion
  const query = qs(offset)
  const vigente = () => version === requestVersion
  error.value = ''
  if (offset === 0) { loading.value = true; loadingMas.value = false }
  else loadingMas.value = true
  try {
    const r = await api<{ items: Item[]; total: number }>(`/sigarh/mantenimiento/guardias-valorizadas?${query}`, { tenant: tenantId.value })
    if (!vigente()) return
    if (offset === 0) items.value = r.items
    else items.value.push(...r.items)
    total.value = r.total
  } catch (e: any) {
    if (vigente()) error.value = apiErr(e, 'Error de conexión')
  } finally {
    if (vigente()) { loading.value = false; loadingMas.value = false }
  }
}
function invalidarResultados() {
  ++requestVersion
  items.value = []
  total.value = 0
  error.value = ''
  loading.value = true
  loadingMas.value = false
}
const cargarMas = () => cargar(items.value.length)

async function cargarConteos() {
  try {
    const [activas, inactivas] = await Promise.all([
      api<{ items: Item[]; total: number }>('/sigarh/mantenimiento/guardias-valorizadas?limit=1&is_active=true', { tenant: tenantId.value }),
      api<{ items: Item[]; total: number }>('/sigarh/mantenimiento/guardias-valorizadas?limit=1&is_active=false', { tenant: tenantId.value }),
    ])
    totalActivas.value = activas.total
    totalInactivas.value = inactivas.total
  } catch { /* las pestañas quedan en 0 si esto falla; no bloquea la lista */ }
}

watch(search, () => {
  clearTimeout(debounceId)
  invalidarResultados()
  debounceId = setTimeout(() => cargar(), 300)
}, { flush: 'sync' })
watch(filtro, () => {
  clearTimeout(debounceId)
  invalidarResultados()
  void cargar()
}, { flush: 'sync' })
onBeforeUnmount(() => { clearTimeout(debounceId); ++requestVersion })

const confirmarEliminar = async (item: Item) => {
  if (!await confirmar('Eliminar esta guardia valorizada?')) return
  try {
    await api(`/sigarh/mantenimiento/guardias-valorizadas/${item.id}`, { method: 'DELETE', tenant: tenantId.value })
    items.value = items.value.filter(i => i.id !== item.id)
    total.value = Math.max(0, total.value - 1)
    if (item.is_active) totalActivas.value = Math.max(0, totalActivas.value - 1)
    else totalInactivas.value = Math.max(0, totalInactivas.value - 1)
  } catch (e: any) { error.value = apiErr(e, 'No se pudo eliminar') }
}

onMounted(() => { cargar(); cargarConteos() })
</script>
