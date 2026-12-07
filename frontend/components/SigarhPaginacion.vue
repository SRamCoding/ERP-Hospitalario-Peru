<template>
  <div class="sigarh-table-footer spag">
    <span>Mostrando <strong>{{ desde }}–{{ hasta }}</strong> de <strong>{{ total }}</strong> {{ etiqueta }}</span>
    <div class="spag-nav">
      <label class="spag-size">Por página
        <select :value="pageSize" class="input-clinical" @change="emit('update:pageSize', Number(($event.target as HTMLSelectElement).value))">
          <option v-for="n in tamanos" :key="n" :value="n">{{ n }}</option>
        </select>
      </label>
      <button class="btn-outline spag-btn" :disabled="page <= 1" title="Primera página" @click="emit('ir', 1)">
        <UIcon name="i-heroicons-chevron-double-left" class="w-4 h-4" />
      </button>
      <button class="btn-outline spag-btn" :disabled="page <= 1" @click="emit('ir', page - 1)">
        <UIcon name="i-heroicons-chevron-left" class="w-4 h-4" /> Anterior
      </button>
      <span class="spag-page">Página {{ page }} de {{ pages }}</span>
      <button class="btn-outline spag-btn" :disabled="page >= pages" @click="emit('ir', page + 1)">
        Siguiente <UIcon name="i-heroicons-chevron-right" class="w-4 h-4" />
      </button>
      <button class="btn-outline spag-btn" :disabled="page >= pages" title="Última página" @click="emit('ir', pages)">
        <UIcon name="i-heroicons-chevron-double-right" class="w-4 h-4" />
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
withDefaults(defineProps<{
  page: number; pages: number; pageSize: number; total: number; desde: number; hasta: number
  etiqueta?: string; tamanos?: number[]
}>(), { etiqueta: 'registros', tamanos: () => [10, 25, 50] })
const emit = defineEmits<{ ir: [page: number]; 'update:pageSize': [size: number] }>()
</script>

<style scoped>
.spag { display: flex; align-items: center; justify-content: space-between; gap: 0.75rem; flex-wrap: wrap; }
.spag-nav { display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap; }
.spag-size { display: flex; align-items: center; gap: 0.4rem; font-size: 0.8125rem; color: var(--ink-soft); }
.spag-size .input-clinical { width: auto; padding: 0.3rem 0.5rem; }
.spag-btn { display: inline-flex; align-items: center; gap: 0.25rem; padding: 0.35rem 0.6rem; font-size: 0.8125rem; }
.spag-btn:disabled { opacity: 0.45; cursor: not-allowed; }
.spag-page { font-size: 0.8125rem; color: var(--ink); min-width: 7.5rem; text-align: center; }
</style>
