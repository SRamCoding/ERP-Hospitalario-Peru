<script setup lang="ts">
definePageMeta({ layout: 'sigarh', title: 'Exámenes de Imagenología' })
const { api } = useApi()
const route = useRoute()
const tenant = route.query.tenant as string
const lista = ref<any[]>([])
const total = ref(0)
const loading = ref(true)
const loadingMas = ref(false)
const error = ref('')
const busqueda = ref('')
const filtroModalidad = ref('')
const modalidades = ref<string[]>([])
const PAGE_SIZE = 50
let requestVersion = 0
let debounceId: ReturnType<typeof setTimeout> | undefined

function qs(offset: number) {
  const p = new URLSearchParams({ limit: String(PAGE_SIZE), offset: String(offset) })
  if (busqueda.value.trim()) p.set('busqueda', busqueda.value.trim())
  if (filtroModalidad.value) p.set('modalidad', filtroModalidad.value)
  return p.toString()
}

async function cargar(offset = 0) {
  if (offset > 0 && (loading.value || loadingMas.value)) return
  const version = ++requestVersion
  const query = qs(offset)
  const vigente = () => version === requestVersion && query === qs(offset)
  error.value = ''
  if (offset === 0) { loading.value = true; loadingMas.value = false }
  else loadingMas.value = true
  try {
    const r = await api<{ items: any[]; total: number }>(`/sigarh/imagenologia/examenes?${query}`, { tenant })
    if (!vigente()) return
    if (offset === 0) lista.value = r.items
    else lista.value.push(...r.items)
    total.value = r.total
  } catch (e: any) {
    if (vigente()) error.value = apiErr(e, 'Error al cargar los exámenes')
  } finally {
    if (vigente()) { loading.value = false; loadingMas.value = false }
  }
}
function invalidarResultados() {
  ++requestVersion
  lista.value = []
  total.value = 0
  error.value = ''
  loading.value = true
  loadingMas.value = false
}
const cargarMas = () => cargar(lista.value.length)

async function cargarModalidades() {
  try {
    const r = await api<{ modalidades: string[] }>('/sigarh/imagenologia/examenes/modalidades', { tenant })
    modalidades.value = r.modalidades
  } catch { /* el filtro simplemente queda vacio si esto falla */ }
}

onMounted(() => { cargar(); cargarModalidades() })

// Busqueda y modalidad ahora se envian al servidor (antes se filtraban
// solo sobre `lista`, lo ya paginado -- ver la misma nota en
// laboratorio/examenes/index.vue). Reinician la paginacion porque el
// resultado filtrado es un conjunto distinto, no una continuacion.
watch(busqueda, () => {
  clearTimeout(debounceId)
  invalidarResultados()
  debounceId = setTimeout(() => cargar(), 300)
}, { flush: 'sync' })
watch(filtroModalidad, () => {
  clearTimeout(debounceId)
  invalidarResultados()
  void cargar()
}, { flush: 'sync' })
onBeforeUnmount(() => { clearTimeout(debounceId); ++requestVersion })
</script>
<template>
  <div class="p-6 space-y-4">
    <div class="flex items-center justify-between">
      <div><h1 class="text-xl font-semibold text-gray-800">Exámenes de Imagenología</h1><p class="text-sm text-gray-500 mt-0.5">Catálogo de estudios de imagen</p></div>
      <NuxtLink :to="`/sigarh/imagenologia/examenes/create?tenant=${tenant}`">
        <button class="flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium text-white" style="background:#1e3a5f"><UIcon name="i-heroicons-plus" class="w-4 h-4" /> Nuevo Examen</button>
      </NuxtLink>
    </div>
    <div class="flex gap-3">
      <input v-model="busqueda" placeholder="Buscar examen..." class="px-3 py-2 border border-gray-200 rounded-lg text-sm w-64" />
      <select v-model="filtroModalidad" class="px-3 py-2 border border-gray-200 rounded-lg text-sm bg-white">
        <option value="">Todas las modalidades</option>
        <option v-for="m in modalidades" :key="m" :value="m">{{ m }}</option>
      </select>
    </div>
    <div class="bg-white rounded-xl border border-gray-200 overflow-hidden">
      <div v-if="loading" class="p-8 text-center text-gray-400">Cargando...</div>
      <div v-else-if="error" role="alert" class="p-8 text-center text-red-500">
        <p>{{ error }}</p>
        <button type="button" class="mt-3 underline" @click="cargar()">Reintentar</button>
      </div>
      <div v-else-if="!lista.length" class="p-8 text-center text-gray-400">No hay exámenes registrados</div>
      <table v-else class="w-full text-sm">
        <thead><tr class="border-b border-gray-100 bg-gray-50">
          <th class="text-left px-4 py-3 font-medium text-gray-600">Nombre</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Código</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Modalidad</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Región Anatómica</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Precio (S/.)</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Activo</th>
          <th class="px-4 py-3"></th>
        </tr></thead>
        <tbody>
          <tr v-for="e in lista" :key="e.id" class="border-b border-gray-50 hover:bg-gray-50">
            <td class="px-4 py-3 font-medium">{{ e.nombre }}</td>
            <td class="px-4 py-3 font-mono text-xs text-gray-600">{{ e.codigo || '—' }}</td>
            <td class="px-4 py-3"><span class="px-2 py-0.5 bg-purple-50 text-purple-700 rounded text-xs">{{ e.modalidad || '—' }}</span></td>
            <td class="px-4 py-3 text-gray-600">{{ e.parte_cuerpo || '—' }}</td>
            <td class="px-4 py-3 text-gray-600">{{ e.precio != null ? e.precio.toFixed(2) : '—' }}</td>
            <td class="px-4 py-3"><UIcon :name="e.is_active ? 'i-heroicons-check-circle' : 'i-heroicons-x-circle'" :class="e.is_active ? 'text-green-500' : 'text-gray-300'" class="w-4 h-4" /></td>
            <td class="px-4 py-3"><NuxtLink :to="`/sigarh/imagenologia/examenes/${e.id}?tenant=${tenant}`" class="text-blue-600 hover:underline text-xs">Editar</NuxtLink></td>
          </tr>
        </tbody>
      </table>
      <div v-if="!loading && lista.length" class="px-4 py-3 flex items-center justify-between border-t border-gray-100 text-xs text-gray-500">
        <span>Mostrando <strong>{{ lista.length }}</strong> de <strong>{{ total }}</strong> exámenes</span>
        <button v-if="lista.length < total" :disabled="loadingMas" class="px-3 py-1.5 rounded-lg border border-gray-200 hover:bg-gray-50" @click="cargarMas">
          <span v-if="loadingMas">Cargando...</span><span v-else>Cargar más</span>
        </button>
      </div>
    </div>
  </div>
</template>
