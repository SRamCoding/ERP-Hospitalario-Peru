<script setup lang="ts">
// Formulario de SIGARH > Config. financiera > Tarifario. Los campos son los del
// modelo real (Tarifario): Caja busca la tarifa por tipo_servicio + especialidad
// + seguro (app/hospital/caja/service.py::buscar_tarifa), así que los valores de
// "tipo" deben coincidir exactamente con los que Caja consulta.
const props = defineProps<{ id?: string }>()
const { api } = useApi()
const route = useRoute()
const router = useRouter()
const tenant = route.query.tenant as string

const TIPOS = [
  { value: 'CONSULTA_EXTERNA', label: 'Consulta externa', caja: true },
  { value: 'EMERGENCIA', label: 'Emergencia', caja: true },
  { value: 'PROCEDIMIENTO', label: 'Procedimiento', caja: false },
  { value: 'HOSPITALIZACION', label: 'Hospitalización', caja: false },
  { value: 'OTROS', label: 'Otros', caja: false },
]

const form = reactive({ descripcion_servicio: '', codigo: '', tipo_servicio: 'CONSULTA_EXTERNA', especialidad_id: '', seguro_id: '', precio: 0, is_active: true })
const especialidades = ref<any[]>([])
const seguros = ref<any[]>([])
const saving = ref(false)
const error = ref('')
const tipoActual = computed(() => TIPOS.find(t => t.value === form.tipo_servicio))

onMounted(async () => {
  const [esp, seg] = await Promise.all([
    api<any[]>('/sigarh/rrhh/especialidades', { tenant, query: { active_only: true } }).catch(() => []),
    api<any[]>('/sigarh/config-financiera/seguros', { tenant }).catch(() => []),
  ])
  especialidades.value = [...esp].sort((a, b) => a.nombre.localeCompare(b.nombre))
  seguros.value = seg
  if (props.id) {
    const t = await api<any>(`/sigarh/config-financiera/tarifario/${props.id}`, { tenant })
    Object.assign(form, { ...t, codigo: t.codigo || '', tipo_servicio: t.tipo_servicio || 'OTROS',
      especialidad_id: t.especialidad_id || '', seguro_id: t.seguro_id || '' })
  }
})

async function guardar() {
  error.value = ''
  if (!form.descripcion_servicio.trim()) return void (error.value = 'Ingrese la descripción del servicio.')
  saving.value = true
  const body = {
    descripcion_servicio: form.descripcion_servicio.trim(), codigo: form.codigo.trim() || null,
    tipo_servicio: form.tipo_servicio, especialidad_id: form.especialidad_id || null,
    seguro_id: form.seguro_id || null, precio: Number(form.precio) || 0, is_active: form.is_active,
  }
  try {
    await api(`/sigarh/config-financiera/tarifario${props.id ? '/' + props.id : ''}`, { method: props.id ? 'PATCH' : 'POST', tenant, body })
    router.push(`/sigarh/config-financiera/tarifario?tenant=${tenant}`)
  } catch (e: any) { error.value = apiErr(e, 'Error al guardar') } finally { saving.value = false }
}
</script>

<template>
  <div class="p-6 max-w-2xl">
    <div class="flex items-center gap-3 mb-6">
      <NuxtLink :to="`/sigarh/config-financiera/tarifario?tenant=${tenant}`" class="text-gray-400 hover:text-gray-600"><UIcon name="i-heroicons-arrow-left" class="w-5 h-5" /></NuxtLink>
      <h1 class="text-xl font-semibold text-gray-800">{{ id ? 'Editar tarifa' : 'Nueva tarifa' }}</h1>
    </div>
    <div class="bg-white rounded-xl border border-gray-200 p-6 space-y-4">
      <div v-if="error" class="p-3 bg-red-50 text-red-600 rounded-lg text-sm">{{ error }}</div>
      <div class="grid grid-cols-2 gap-4">
        <div class="col-span-2"><label class="block text-sm font-medium text-gray-700 mb-1">Servicio</label><input v-model="form.descripcion_servicio" type="text" maxlength="255" placeholder="Ej: Consulta externa - Medicina Interna" class="w-full px-3 py-2 border border-gray-200 rounded-lg text-sm" /></div>
        <div><label class="block text-sm font-medium text-gray-700 mb-1">Código</label><input v-model="form.codigo" type="text" maxlength="50" class="w-full px-3 py-2 border border-gray-200 rounded-lg text-sm" /></div>
        <div><label class="block text-sm font-medium text-gray-700 mb-1">Tipo de servicio</label>
          <select v-model="form.tipo_servicio" class="w-full px-3 py-2 border border-gray-200 rounded-lg text-sm">
            <option v-for="t in TIPOS" :key="t.value" :value="t.value">{{ t.label }}</option>
          </select>
        </div>
        <div><label class="block text-sm font-medium text-gray-700 mb-1">Especialidad</label>
          <select v-model="form.especialidad_id" class="w-full px-3 py-2 border border-gray-200 rounded-lg text-sm">
            <option value="">Todas (tarifa general)</option>
            <option v-for="e in especialidades" :key="e.id" :value="e.id">{{ e.nombre }}</option>
          </select>
        </div>
        <div><label class="block text-sm font-medium text-gray-700 mb-1">Seguro / financiador</label>
          <select v-model="form.seguro_id" class="w-full px-3 py-2 border border-gray-200 rounded-lg text-sm">
            <option value="">Particular / sin seguro</option>
            <option v-for="s in seguros" :key="s.id" :value="s.id">{{ s.nombre }}</option>
          </select>
          <p class="text-xs text-gray-400 mt-1">Cada tarifa aplica a un solo pagador: para SIS, EsSalud y particular cree una tarifa por cada uno.</p>
        </div>
        <div><label class="block text-sm font-medium text-gray-700 mb-1">Precio (S/)</label><input v-model.number="form.precio" type="number" step="0.01" min="0" class="w-full px-3 py-2 border border-gray-200 rounded-lg text-sm" /></div>
        <div class="flex items-end pb-2 gap-2"><input v-model="form.is_active" type="checkbox" id="activo" class="rounded" /><label for="activo" class="text-sm text-gray-700">Activo</label></div>
      </div>
      <p class="text-xs text-gray-500">
        <template v-if="tipoActual?.caja">Caja aplica esta tarifa al cobrar: primero busca la que coincide con especialidad y seguro, luego solo seguro, luego solo especialidad y al final la general.</template>
        <template v-else>Este tipo queda registrado en el catálogo de servicios; Caja hoy solo cobra con tarifario la consulta externa y la emergencia. Laboratorio e imágenes toman el precio de su propio catálogo de exámenes.</template>
      </p>
      <div class="flex justify-end gap-3 pt-2">
        <NuxtLink :to="`/sigarh/config-financiera/tarifario?tenant=${tenant}`"><button class="px-4 py-2 rounded-lg text-sm border border-gray-200 text-gray-600">Cancelar</button></NuxtLink>
        <button @click="guardar" :disabled="saving" class="px-4 py-2 rounded-lg text-sm font-medium text-white disabled:opacity-50" style="background:#1e3a5f">{{ saving ? 'Guardando...' : (id ? 'Guardar cambios' : 'Guardar') }}</button>
      </div>
    </div>
  </div>
</template>
