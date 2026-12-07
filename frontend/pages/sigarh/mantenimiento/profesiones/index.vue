<template>
  <div class="sigarh-index-container">

    <div class="sigarh-page-header">
      <div class="sigarh-header-left">
        <div class="sigarh-header-icon" style="background: var(--teal-soft)">
          <UIcon name="i-heroicons-academic-cap" class="w-5 h-5" style="color: var(--teal)" />
        </div>
        <div>
          <h1 class="page-title">Profesiones</h1>
          <p class="page-subtitle">Catalogo comun del personal de salud y su grupo ocupacional</p>
        </div>
      </div>
      <NuxtLink :to="`/sigarh/mantenimiento/profesiones/create?tenant=${tenantId}`" class="btn-primary">
        <UIcon name="i-heroicons-plus" class="w-4 h-4" />
        Nueva Profesion
      </NuxtLink>
    </div>
    <p style="color: var(--ink-soft); font-size: 0.8125rem; margin: -0.75rem 0 1rem">
      Base: profesiones del D. Leg. 1153, tecnicos y auxiliares asistenciales. La clasificacion administrativa es una
      configuracion operativa; no cambia la profesion del trabajador.
    </p>

    <div class="sigarh-stats-grid">
      <div class="sigarh-stat-card" style="border-left-color: var(--teal)">
        <div class="sigarh-stat-icon" style="background: var(--teal-soft)">
          <UIcon name="i-heroicons-academic-cap" class="w-5 h-5" style="color: var(--teal)" />
        </div>
        <div>
          <div class="sigarh-stat-value">{{ total }}</div>
          <div class="sigarh-stat-label">Total Profesiones</div>
        </div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--green)">
        <div class="sigarh-stat-icon" style="background: var(--green-soft)">
          <UIcon name="i-heroicons-check-circle" class="w-5 h-5" style="color: var(--green)" />
        </div>
        <div>
          <div class="sigarh-stat-value">{{ totalActivas }}</div>
          <div class="sigarh-stat-label">Activas</div>
        </div>
      </div>
      <div class="sigarh-stat-card" style="border-left-color: var(--amber)">
        <div class="sigarh-stat-icon" style="background: var(--amber-soft)">
          <UIcon name="i-heroicons-x-circle" class="w-5 h-5" style="color: var(--amber)" />
        </div>
        <div>
          <div class="sigarh-stat-value">{{ totalInactivas }}</div>
          <div class="sigarh-stat-label">Inactivas</div>
        </div>
      </div>
    </div>

    <div class="sigarh-table-container">
      <div class="sigarh-filter-bar">
        <div class="sigarh-filter-left">
          <div class="sigarh-search-wrapper">
            <UIcon name="i-heroicons-magnifying-glass" class="sigarh-search-icon" />
            <input v-model="search" type="text" placeholder="Buscar profesion, codigo o grupo..." class="sigarh-search-input" />
          </div>
          <div class="sigarh-filter-group">
            <button @click="filtro = 'all'" class="sigarh-filter-btn" :class="{ active: filtro === 'all' }">
              Todas <span class="sigarh-filter-count">{{ total }}</span>
            </button>
            <button @click="filtro = 'active'" class="sigarh-filter-btn" :class="{ active: filtro === 'active' }">
              Activas <span class="sigarh-filter-count">{{ totalActivas }}</span>
            </button>
            <button @click="filtro = 'inactive'" class="sigarh-filter-btn" :class="{ active: filtro === 'inactive' }">
              Inactivas <span class="sigarh-filter-count">{{ totalInactivas }}</span>
            </button>
          </div>
        </div>
        <div style="display: flex; align-items: center; gap: 0.75rem;">
          <span class="sigarh-result-count">{{ total }} resultados</span>
          <button v-if="search || filtro !== 'all'" @click="search = ''; filtro = 'all'" class="sigarh-clear-btn">Limpiar</button>
        </div>
      </div>

      <div v-if="loading" class="sigarh-table-state">
        <UIcon name="i-heroicons-arrow-path" class="w-8 h-8 animate-spin" style="color: var(--teal)" />
        <p style="color: var(--ink-soft)">Cargando profesiones...</p>
      </div>
      <div v-else-if="error" class="sigarh-table-state">
        <UIcon name="i-heroicons-exclamation-triangle" class="w-8 h-8" style="color: var(--alert)" />
        <p style="color: var(--alert)">{{ error }}</p>
        <button @click="cargar()" class="btn-outline">Reintentar</button>
      </div>
      <div v-else-if="!items.length" class="sigarh-table-state">
        <UIcon name="i-heroicons-academic-cap" class="w-12 h-12" style="color: var(--ink-soft); opacity: 0.4" />
        <div>
          <p style="font-weight: 600; color: var(--ink); margin: 0">Sin profesiones registradas</p>
          <p style="color: var(--ink-soft); font-size: 0.875rem; margin: 0.25rem 0 0 0">Comienza creando una profesion del hospital</p>
        </div>
        <NuxtLink :to="`/sigarh/mantenimiento/profesiones/create?tenant=${tenantId}`" class="btn-primary">
          <UIcon name="i-heroicons-plus" class="w-4 h-4" /> Nueva Profesion
        </NuxtLink>
      </div>

      <div v-else class="sigarh-table-responsive">
        <table class="sigarh-table">
          <thead>
            <tr>
              <th style="width: 28%">Profesion</th>
              <th style="width: 20%">Grupo Ocupacional</th>
              <th style="width: 20%">Colegio Profesional</th>
              <th style="width: 12%">Origen</th>
              <th style="width: 10%">Estado</th>
              <th style="width: 10%; text-align: right">Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in items" :key="item.id">
              <td>
                <div class="sigarh-item-cell">
                  <div class="sigarh-item-icon" style="background: var(--teal-soft)">
                    <UIcon name="i-heroicons-academic-cap" class="w-4 h-4" style="color: var(--teal)" />
                  </div>
                  <div>
                    <span class="sigarh-item-name">{{ item.nombre }}</span>
                    <div v-if="item.codigo" class="sigarh-code-badge" style="margin-top: 0.25rem; display: inline-block">{{ item.codigo }}</div>
                  </div>
                </div>
              </td>
              <td>{{ nombreGrupo(item.grupo_ocupacional_id) }}</td>
              <td style="color: var(--ink-soft)">{{ item.colegio_profesional || '-' }}</td>
              <td>
                <span class="badge" :class="item.es_base ? 'badge--neutral' : 'badge--ok'">
                  {{ item.es_base ? 'Catalogo base' : 'Del hospital' }}
                </span>
              </td>
              <td>
                <span class="badge" :class="item.is_active ? 'badge--ok' : 'badge--neutral'">
                  {{ item.is_active ? 'Activa' : 'Inactiva' }}
                </span>
              </td>
              <td style="text-align: right">
                <div class="sigarh-actions">
                  <NuxtLink :to="`/sigarh/mantenimiento/profesiones/${item.id}?tenant=${tenantId}`" class="sigarh-action-btn" :title="item.es_base ? 'Configurar' : 'Editar'">
                    <UIcon name="i-heroicons-pencil-square" class="w-4 h-4" style="color: var(--teal)" />
                  </NuxtLink>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
        <div class="sigarh-table-footer">
          Mostrando <strong>{{ items.length }}</strong> de <strong>{{ total }}</strong> profesiones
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
definePageMeta({ layout: 'sigarh', middleware: ['auth'] })

interface Item {
  id: string
  nombre: string
  codigo: string | null
  grupo_ocupacional_id: string
  colegio_profesional: string | null
  categoria_personal: string | null
  es_base: boolean
  is_active: boolean
}

const { api } = useApi()
const route = useRoute()
const tenantId = computed(() => route.query.tenant as string || '')
const items = ref<Item[]>([])
const total = ref(0)
const totalActivas = ref(0)
const totalInactivas = ref(0)
const grupos = ref<any[]>([])
const loading = ref(true)
const loadingMas = ref(false)
const error = ref('')
const search = ref('')
const filtro = ref<'all' | 'active' | 'inactive'>('all')
const PAGE_SIZE = 50
let requestVersion = 0
let debounceId: ReturnType<typeof setTimeout> | undefined

const nombreGrupo = (id: string) => grupos.value.find(g => g.id === id)?.nombre || '-'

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
    const r = await api<{ items: Item[]; total: number }>(`/sigarh/mantenimiento/profesiones?${query}`)
    if (!vigente()) return
    if (offset === 0) items.value = r.items
    else items.value.push(...r.items)
    total.value = r.total
  } catch (e: any) {
    if (vigente()) error.value = apiErr(e, 'No se pudo cargar el catalogo')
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
      api<{ items: Item[]; total: number }>('/sigarh/mantenimiento/profesiones?limit=1&is_active=true'),
      api<{ items: Item[]; total: number }>('/sigarh/mantenimiento/profesiones?limit=1&is_active=false'),
    ])
    totalActivas.value = activas.total
    totalInactivas.value = inactivas.total
  } catch { /* las pestañas quedan en 0 si esto falla; no bloquea la lista */ }
}

async function cargarGrupos() {
  try {
    const g = await api<{ items: any[]; total: number }>('/sigarh/mantenimiento/grupos-ocupacionales?limit=500')
    grupos.value = g.items
  } catch { /* los nombres de grupo quedan en "-" si esto falla */ }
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

onMounted(() => { cargar(); cargarConteos(); cargarGrupos() })
</script>
