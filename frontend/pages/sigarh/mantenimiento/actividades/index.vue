<template>
  <div class="sigarh-index-container">

    <div class="sigarh-page-header">
      <div class="sigarh-header-left">
        <div class="sigarh-header-icon" style="background: var(--orange-soft)">
          <UIcon name="i-heroicons-bolt" class="w-5 h-5" style="color: var(--orange)" />
        </div>
        <div>
          <h1 class="page-title">Actividades</h1>
          <p class="page-subtitle">Actividades especificas complementarias</p>
        </div>
      </div>
      <NuxtLink :to="`/sigarh/mantenimiento/actividades/create?tenant=${tenantId}`" class="btn-primary">
        <UIcon name="i-heroicons-plus" class="w-4 h-4" />
        Nueva Actividad
      </NuxtLink>
    </div>

    <div class="sigarh-stats-grid">
      <div class="sigarh-stat-card" style="border-left-color: var(--orange)">
        <div class="sigarh-stat-icon" style="background: var(--orange-soft)">
          <UIcon name="i-heroicons-bolt" class="w-5 h-5" style="color: var(--orange)" />
        </div>
        <div>
          <div class="sigarh-stat-value">{{ total }}</div>
          <div class="sigarh-stat-label">Total Actividades</div>
        </div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--green)">
        <div class="sigarh-stat-icon" style="background: var(--green-soft)">
          <UIcon name="i-heroicons-check-circle" class="w-5 h-5" style="color: var(--green)" />
        </div>
        <div>
          <div class="sigarh-stat-value">{{ totalActivos }}</div>
          <div class="sigarh-stat-label">Activas</div>
        </div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--amber)">
        <div class="sigarh-stat-icon" style="background: var(--amber-soft)">
          <UIcon name="i-heroicons-x-circle" class="w-5 h-5" style="color: var(--amber)" />
        </div>
        <div>
          <div class="sigarh-stat-value">{{ totalInactivos }}</div>
          <div class="sigarh-stat-label">Inactivas</div>
        </div>
      </div>
    </div>

    <div class="sigarh-table-container">
      <div class="sigarh-filter-bar">
        <div class="sigarh-filter-left">
          <div class="sigarh-search-wrapper">
            <UIcon name="i-heroicons-magnifying-glass" class="sigarh-search-icon" />
            <input v-model="search" type="text" placeholder="Buscar actividad por nombre o codigo..." class="sigarh-search-input" />
          </div>
          <div class="sigarh-filter-group">
            <button @click="filtro = 'all'" class="sigarh-filter-btn" :class="{ active: filtro === 'all' }">
              Todas <span class="sigarh-filter-count">{{ total }}</span>
            </button>
            <button @click="filtro = 'active'" class="sigarh-filter-btn" :class="{ active: filtro === 'active' }">
              Activas <span class="sigarh-filter-count">{{ totalActivos }}</span>
            </button>
            <button @click="filtro = 'inactive'" class="sigarh-filter-btn" :class="{ active: filtro === 'inactive' }">
              Inactivas <span class="sigarh-filter-count">{{ totalInactivos }}</span>
            </button>
          </div>
        </div>
        <span class="sigarh-result-count">{{ total }} resultados</span>
      </div>

      <div v-if="loading" class="sigarh-table-state">
        <UIcon name="i-heroicons-arrow-path" class="w-8 h-8 animate-spin" style="color: var(--orange)" />
        <p style="color: var(--ink-soft)">Cargando actividades...</p>
      </div>
      <div v-else-if="error" class="sigarh-table-state">
        <UIcon name="i-heroicons-exclamation-triangle" class="w-8 h-8" style="color: var(--alert)" />
        <p style="color: var(--alert)">{{ error }}</p>
        <button @click="cargar()" class="btn-outline">Reintentar</button>
      </div>
      <div v-else-if="!items.length" class="sigarh-table-state">
        <UIcon name="i-heroicons-bolt" class="w-12 h-12" style="color: var(--ink-soft); opacity: 0.4" />
        <div>
          <p style="font-weight: 600; color: var(--ink); margin: 0">Sin actividades registradas</p>
          <p style="color: var(--ink-soft); font-size: 0.875rem; margin: 0.25rem 0 0 0">Comienza creando una actividad</p>
        </div>
        <NuxtLink :to="`/sigarh/mantenimiento/actividades/create?tenant=${tenantId}`" class="btn-primary">
          <UIcon name="i-heroicons-plus" class="w-4 h-4" /> Nueva Actividad
        </NuxtLink>
      </div>

      <div v-else class="sigarh-table-responsive">
        <table class="sigarh-table">
          <thead>
            <tr>
              <th style="width: 32%">Nombre</th>
              <th style="width: 15%">Codigo</th>
              <th style="width: 25%">Tipo de Actividad</th>
              <th style="width: 13%">Consultorio</th>
              <th style="width: 8%">Estado</th>
              <th style="width: 7%; text-align: right">Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in items" :key="item.id">
              <td>
                <div class="sigarh-item-cell">
                  <div class="sigarh-item-icon" style="background: var(--orange-soft)">
                    <UIcon name="i-heroicons-bolt" class="w-4 h-4" style="color: var(--orange)" />
                  </div>
                  <span class="sigarh-item-name">{{ item.nombre }}</span>
                </div>
              </td>
              <td>
                <span v-if="item.codigo" class="sigarh-code-badge">{{ item.codigo }}</span>
                <span v-else style="color: var(--ink-soft)">-</span>
              </td>
              <td style="color: var(--ink-soft); font-size: 0.8125rem">{{ tipoNombre(item.tipo_actividad_id) }}</td>
              <td>
                <span class="badge" :class="item.requiere_consultorio ? 'badge--ok' : 'badge--neutral'">
                  {{ item.requiere_consultorio ? 'Si' : 'No' }}
                </span>
              </td>
              <td>
                <span class="badge" :class="item.is_active ? 'badge--ok' : 'badge--neutral'">
                  {{ item.is_active ? 'Activo' : 'Inactivo' }}
                </span>
              </td>
              <td style="text-align: right">
                <div class="sigarh-actions">
                  <NuxtLink :to="`/sigarh/mantenimiento/actividades/${item.id}?tenant=${tenantId}`" class="sigarh-action-btn" title="Editar">
                    <UIcon name="i-heroicons-pencil-square" class="w-4 h-4" style="color: var(--teal)" />
                  </NuxtLink>
                  <button class="sigarh-action-btn danger" title="Eliminar" @click="confirmarEliminar(item)">
                    <UIcon name="i-heroicons-trash" class="w-4 h-4" style="color: var(--alert)" />
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
        <div class="sigarh-table-footer">
          Mostrando <strong>{{ items.length }}</strong> de <strong>{{ total }}</strong> actividades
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

interface Item {
  id: string
  nombre: string
  codigo: string | null
  tipo_actividad_id: string | null
  requiere_consultorio: boolean
  is_active: boolean
}

const { api } = useApi()
const route = useRoute()
const tenantId = computed(() => route.query.tenant as string || '')
const items = ref<Item[]>([])
const tipos = ref<any[]>([])
const total = ref(0)
const totalActivos = ref(0)
const totalInactivos = ref(0)
const loading = ref(true)
const loadingMas = ref(false)
const error = ref('')
const search = ref('')
const filtro = ref<'all' | 'active' | 'inactive'>('all')
const PAGE_SIZE = 50
let requestVersion = 0
let debounceId: ReturnType<typeof setTimeout> | undefined

const tipoNombre = (id: string | null) => tipos.value.find(t => t.id === id)?.nombre || '-'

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
    const r = await api<{ items: Item[]; total: number }>(`/sigarh/mantenimiento/actividades?${query}`)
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

// Conteos de pestañas Activas/Inactivas: totales del catálogo COMPLETO,
// independientes de la búsqueda y de la página cargada -- por eso van
// contra el servidor con limit=1 (solo interesa el `total`), no contra
// `items` (que solo trae la página visible).
async function cargarConteos() {
  try {
    const [activas, inactivas] = await Promise.all([
      api<{ items: Item[]; total: number }>('/sigarh/mantenimiento/actividades?limit=1&is_active=true'),
      api<{ items: Item[]; total: number }>('/sigarh/mantenimiento/actividades?limit=1&is_active=false'),
    ])
    totalActivos.value = activas.total
    totalInactivos.value = inactivas.total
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
  if (!await confirmar(`Eliminar "${item.nombre}"?`)) return
  try {
    await api(`/sigarh/mantenimiento/actividades/${item.id}`, { method: 'DELETE' })
    items.value = items.value.filter(i => i.id !== item.id)
    total.value = Math.max(0, total.value - 1)
    if (item.is_active) totalActivos.value = Math.max(0, totalActivos.value - 1)
    else totalInactivos.value = Math.max(0, totalInactivos.value - 1)
  } catch (e: any) { error.value = apiErr(e, 'No se pudo eliminar') }
}

onMounted(() => {
  cargar()
  cargarConteos()
  api<{ items: any[]; total: number }>('/sigarh/mantenimiento/tipos-actividad').then(r => { tipos.value = r.items }).catch(() => {})
})
</script>
