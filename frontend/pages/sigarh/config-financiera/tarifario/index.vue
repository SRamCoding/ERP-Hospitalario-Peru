<script setup lang="ts">
definePageMeta({ layout: 'sigarh', title: 'Tarifario' })
const { api } = useApi()
const route = useRoute()
const tenant = route.query.tenant as string
const TIPOS: Record<string, string> = {
  CONSULTA_EXTERNA: 'Consulta externa', EMERGENCIA: 'Emergencia', PROCEDIMIENTO: 'Procedimiento',
  HOSPITALIZACION: 'Hospitalización', OTROS: 'Otros',
}
const lista = ref<any[]>([])
const especialidades = ref<Record<string, string>>({})
const seguros = ref<Record<string, string>>({})
const loading = ref(true)
const busqueda = ref('')
const tipo = ref('')
onMounted(async () => {
  const [tar, esp, seg] = await Promise.all([
    api<any[]>('/sigarh/config-financiera/tarifario', { tenant }),
    api<any[]>('/sigarh/rrhh/especialidades', { tenant }).catch(() => []),
    api<any[]>('/sigarh/config-financiera/seguros', { tenant }).catch(() => []),
  ])
  lista.value = tar
  especialidades.value = Object.fromEntries(esp.map((e: any) => [e.id, e.nombre]))
  seguros.value = Object.fromEntries(seg.map((s: any) => [s.id, s.nombre]))
  loading.value = false
})
const listaFiltrada = computed(() => {
  const q = busqueda.value.trim().toLowerCase()
  return lista.value
    .filter(t => !tipo.value || t.tipo_servicio === tipo.value)
    .filter(t => !q || [t.descripcion_servicio, t.codigo, especialidades.value[t.especialidad_id], seguros.value[t.seguro_id]]
      .some(v => v?.toLowerCase().includes(q)))
    .sort((a, b) => a.descripcion_servicio.localeCompare(b.descripcion_servicio))
})
const soles = (v: number) => 'S/ ' + Number(v || 0).toFixed(2)
</script>
<template>
  <div class="p-6 space-y-4">
    <div class="flex items-center justify-between">
      <div><h1 class="text-xl font-semibold text-gray-800">Tarifario</h1><p class="text-sm text-gray-500 mt-0.5">Precios por servicio, especialidad y seguro que aplica Caja al cobrar</p></div>
      <NuxtLink :to="`/sigarh/config-financiera/tarifario/create?tenant=${tenant}`">
        <button class="flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium text-white" style="background:#1e3a5f"><UIcon name="i-heroicons-plus" class="w-4 h-4" /> Nueva tarifa</button>
      </NuxtLink>
    </div>
    <div class="flex flex-wrap gap-3">
      <input v-model="busqueda" placeholder="Buscar servicio, código, especialidad o seguro..." class="w-full max-w-sm px-3 py-2 border border-gray-200 rounded-lg text-sm" />
      <select v-model="tipo" class="px-3 py-2 border border-gray-200 rounded-lg text-sm">
        <option value="">Todos los tipos</option>
        <option v-for="(label, value) in TIPOS" :key="value" :value="value">{{ label }}</option>
      </select>
    </div>
    <div class="bg-white rounded-xl border border-gray-200 overflow-hidden">
      <div v-if="loading" class="p-8 text-center text-gray-400">Cargando...</div>
      <div v-else-if="!listaFiltrada.length" class="p-8 text-center text-gray-400">No hay tarifas registradas</div>
      <table v-else class="w-full text-sm">
        <thead><tr class="border-b border-gray-100 bg-gray-50">
          <th class="text-left px-4 py-3 font-medium text-gray-600">Servicio</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Código</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Tipo</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Especialidad</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Seguro</th>
          <th class="text-right px-4 py-3 font-medium text-gray-600">Precio</th>
          <th class="text-left px-4 py-3 font-medium text-gray-600">Activo</th>
          <th class="px-4 py-3"></th>
        </tr></thead>
        <tbody>
          <tr v-for="t in listaFiltrada" :key="t.id" class="border-b border-gray-50 hover:bg-gray-50">
            <td class="px-4 py-3 font-medium">{{ t.descripcion_servicio }}</td>
            <td class="px-4 py-3 font-mono text-xs text-gray-600">{{ t.codigo || '—' }}</td>
            <td class="px-4 py-3 text-gray-600">{{ TIPOS[t.tipo_servicio] || t.tipo_servicio || '—' }}</td>
            <td class="px-4 py-3 text-gray-600">{{ especialidades[t.especialidad_id] || 'Todas' }}</td>
            <td class="px-4 py-3 text-gray-600">{{ seguros[t.seguro_id] || 'Particular' }}</td>
            <td class="px-4 py-3 text-right font-medium tabular-nums">{{ soles(t.precio) }}</td>
            <td class="px-4 py-3"><UIcon :name="t.is_active ? 'i-heroicons-check-circle' : 'i-heroicons-x-circle'" :class="t.is_active ? 'text-green-500' : 'text-gray-300'" class="w-4 h-4" /></td>
            <td class="px-4 py-3"><NuxtLink :to="`/sigarh/config-financiera/tarifario/${t.id}?tenant=${tenant}`" class="text-blue-600 hover:underline text-xs">Editar</NuxtLink></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
