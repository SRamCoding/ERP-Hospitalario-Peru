<template>
  <Transition name="dig-drawer">
    <div v-if="historia" class="dig-overlay" @click.self="emit('close')">
      <aside class="dig-drawer" role="dialog" aria-modal="true" aria-labelledby="dig-title">
        <header class="dig-head">
          <div>
            <h2 id="dig-title" class="dig-title">{{ historia.patient_name }}</h2>
            <p class="dig-sub">HC {{ historia.record_number }} · {{ historia.document_type }} {{ historia.document_number || '—' }}</p>
          </div>
          <button class="btn-secondary btn-sm" @click="emit('close')">
            <UIcon name="i-heroicons-x-mark" class="w-4 h-4" />
            Cerrar
          </button>
        </header>

        <div class="dig-import">
          <div>
            <strong>Sistema de digitalización</strong>
            <p>Trae las hojas escaneadas de la HC física (imagen + texto reconocido) usando el DNI o N.° de HC del paciente.</p>
          </div>
          <button class="btn-primary" :disabled="importing" @click="importar">
            <UIcon :name="importing ? 'i-heroicons-arrow-path' : 'i-heroicons-document-arrow-down'" class="w-4 h-4" :class="{ 'animate-spin': importing }" />
            {{ importing ? 'Importando…' : 'Importar digitalización' }}
          </button>
        </div>

        <div v-if="error" class="error-banner">
          <UIcon name="i-heroicons-exclamation-triangle" class="w-4 h-4 shrink-0" />
          {{ error }}
        </div>
        <div v-if="resumen" class="success-banner">
          <UIcon name="i-heroicons-check-circle" class="w-4 h-4 shrink-0" />
          <span>
            {{ resumen.importados }} importado(s), {{ resumen.duplicados }} ya existían<template v-if="resumen.rechazados.length">, {{ resumen.rechazados.length }} rechazado(s): {{ resumen.rechazados.map(r => r.referencia + ' (' + r.motivo + ')').join('; ') }}</template>.
          </span>
        </div>

        <div class="dig-search">
          <UIcon name="i-heroicons-magnifying-glass" class="w-4 h-4" />
          <input v-model="q" class="input-clinical" placeholder="Buscar en el texto de los documentos…" maxlength="200" @keyup.enter="cargar()" />
          <button class="btn-secondary btn-sm" @click="cargar()">Buscar</button>
        </div>

        <div v-if="loading" class="dig-empty">Cargando documentos…</div>
        <div v-else-if="!docs.length" class="dig-empty">
          <UIcon name="i-heroicons-document-magnifying-glass" class="w-8 h-8" />
          {{ q ? 'Ningún documento contiene ese texto.' : 'Esta HC aún no tiene documentos digitalizados. Use «Importar digitalización».' }}
        </div>

        <div v-else class="dig-body">
          <nav class="dig-list" aria-label="Documentos digitalizados">
            <button v-for="d in docs" :key="d.id" class="dig-item" :class="{ 'dig-item--active': actual?.id === d.id }" @click="abrir(d)">
              <UIcon name="i-heroicons-document-text" class="w-5 h-5 shrink-0" />
              <span class="dig-item-text">
                <strong>{{ d.tipo_documento }}</strong>
                <small>{{ fecha(d.fecha_documento) }}{{ d.pagina ? ' · pág. ' + d.pagina : '' }}</small>
              </span>
            </button>
          </nav>

          <section v-if="actual" class="dig-viewer">
            <div class="dig-meta">
              <span class="dig-chip">{{ actual.tipo_documento }}</span>
              <span>{{ fecha(actual.fecha_documento) }}</span>
              <span>Origen: {{ actual.sistema_origen }} · {{ actual.referencia_externa }}</span>
            </div>
            <div class="dig-columns" :class="{ 'dig-columns--zoom': zoom }">
              <button v-if="actual.imagen" type="button" class="dig-image" :title="zoom ? 'Reducir' : 'Ampliar imagen'" @click="zoom = !zoom">
                <img :src="actual.imagen" :alt="'Hoja escaneada: ' + actual.tipo_documento" />
              </button>
              <div v-else class="dig-image dig-image--none">Sin imagen</div>
              <div class="dig-text">
                <div class="dig-text-head">
                  <span>Texto reconocido (OCR)</span>
                  <button class="btn-secondary btn-sm" @click="copiar">
                    <UIcon name="i-heroicons-clipboard-document" class="w-4 h-4" />
                    Copiar
                  </button>
                </div>
                <pre><template v-for="(parte, i) in resaltado" :key="i"><mark v-if="parte.hit">{{ parte.t }}</mark><template v-else>{{ parte.t }}</template></template></pre>
              </div>
            </div>
            <p class="dig-proof">Importado por {{ actual.importado_por }} · {{ fechaHora(actual.created_at) }} · SHA-256 {{ actual.sha256.slice(0, 16) }}…</p>
          </section>
        </div>
      </aside>
    </div>
  </Transition>
</template>

<script setup lang="ts">
interface Historia {
  id: string
  patient_name: string
  document_type: string
  document_number: string | null
  record_number: string
  is_digitized: boolean
}

const props = defineProps<{ historia: Historia | null }>()
const emit = defineEmits<{ close: []; updated: [historia: Historia] }>()

const { api } = useApi()
const base = computed(() => '/app/archivo-clinico/historias/' + props.historia?.id)
const docs = ref<any[]>([])
const actual = ref<any>(null)
const q = ref('')
const buscado = ref('')
const loading = ref(false)
const importing = ref(false)
const error = ref('')
const resumen = ref<any>(null)
const zoom = ref(false)

const fecha = (v: string | null) => v ? v.slice(0, 10).split('-').reverse().join('/') : 'Sin fecha'
const fechaHora = (v: string) => new Intl.DateTimeFormat('es-PE', { dateStyle: 'short', timeStyle: 'short', timeZone: 'America/Lima' })
  .format(new Date(/(Z|[+-]\d{2}:\d{2})$/.test(v) ? v : v + 'Z'))

// Parte el texto OCR en tramos para resaltar lo buscado sin usar v-html.
const resaltado = computed(() => {
  const texto: string = actual.value?.texto || ''
  const term = buscado.value.trim()
  if (!term) return [{ t: texto, hit: false }]
  const alternativas = term.split(/\s+/).map(s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')
  const esTermino = new RegExp('^(?:' + alternativas + ')$', 'i')
  return texto.split(new RegExp('(' + alternativas + ')', 'gi')).filter(Boolean).map(t => ({ t, hit: esTermino.test(t) }))
})

async function cargar(seleccionar?: string) {
  if (!props.historia) return
  loading.value = true
  error.value = ''
  try {
    const r = await api<any>(base.value + '/documentos', { query: { q: q.value.trim() || undefined } })
    buscado.value = q.value
    docs.value = r.items
    const siguiente = docs.value.find(d => d.id === (seleccionar || actual.value?.id)) || docs.value[0]
    if (siguiente) await abrir(siguiente)
    else actual.value = null
  } catch (e) {
    error.value = apiErr(e, 'No se pudieron cargar los documentos.')
  } finally {
    loading.value = false
  }
}

async function abrir(d: any) {
  try {
    actual.value = await api<any>(base.value + '/documentos/' + d.id)
  } catch (e) {
    error.value = apiErr(e, 'No se pudo abrir el documento.')
  }
}

async function importar() {
  importing.value = true
  error.value = ''
  resumen.value = null
  try {
    resumen.value = await api<any>(base.value + '/digitalizacion/importar', { method: 'POST' })
    emit('updated', resumen.value.historia)
    q.value = ''
    await cargar()
  } catch (e) {
    error.value = apiErr(e, 'No se pudo importar desde el sistema de digitalización.')
  } finally {
    importing.value = false
  }
}

async function copiar() {
  try {
    await navigator.clipboard.writeText(actual.value?.texto || '')
  } catch {
    error.value = 'El navegador no permitió copiar el texto.'
  }
}

function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape' && props.historia) emit('close')
}

watch(() => props.historia?.id, (id) => {
  docs.value = []
  actual.value = null
  resumen.value = null
  error.value = ''
  q.value = ''
  buscado.value = ''
  if (id) void cargar()
}, { immediate: true })

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<style scoped>
.dig-overlay {
  position: fixed;
  inset: 0;
  z-index: 60;
  background: rgba(8, 27, 61, 0.35);
  display: flex;
  justify-content: flex-end;
}
.dig-drawer {
  width: min(1100px, 100%);
  height: 100%;
  overflow-y: auto;
  background: var(--mist, #f5f7fa);
  box-shadow: var(--shadow-lg);
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
.dig-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; }
.dig-title { font-size: 1.25rem; font-weight: 600; color: var(--ink); margin: 0; }
.dig-sub { margin: 0.25rem 0 0; font-size: 0.8125rem; color: var(--ink-soft); }
.dig-import {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1rem 1.25rem;
  background: var(--paper);
  border: 1px solid var(--line);
  border-left: 4px solid var(--teal);
  border-radius: var(--radius-lg);
}
.dig-import strong { color: var(--ink); }
.dig-import p { margin: 0.25rem 0 0; font-size: 0.8125rem; color: var(--ink-soft); }
.dig-search {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--ink-soft);
}
.dig-search .input-clinical { flex: 1; }
.dig-empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  padding: 3rem 1rem;
  color: var(--ink-soft);
  background: var(--paper);
  border: 1px dashed var(--line);
  border-radius: var(--radius-lg);
  text-align: center;
}
.dig-body { display: grid; grid-template-columns: 240px 1fr; gap: 1rem; min-height: 0; }
.dig-list { display: flex; flex-direction: column; gap: 0.375rem; }
.dig-item {
  display: flex;
  align-items: center;
  gap: 0.625rem;
  padding: 0.625rem 0.75rem;
  text-align: left;
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 10px;
  color: var(--ink-soft);
  cursor: pointer;
  transition: border-color 0.15s ease, background 0.15s ease;
}
.dig-item:hover { border-color: var(--teal); }
.dig-item--active { border-color: var(--teal); background: var(--teal-soft); color: var(--teal); }
.dig-item-text { display: flex; flex-direction: column; min-width: 0; }
.dig-item-text strong { color: var(--ink); font-size: 0.875rem; }
.dig-item-text small { font-size: 0.75rem; }
.dig-viewer {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: var(--radius-lg);
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  min-width: 0;
}
.dig-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem; font-size: 0.8125rem; color: var(--ink-soft); }
.dig-chip { padding: 0.125rem 0.625rem; border-radius: 999px; background: var(--teal-soft); color: var(--teal); font-weight: 500; }
.dig-columns { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 1rem; }
.dig-image {
  display: block;
  border: 1px solid var(--line);
  border-radius: 8px;
  overflow: hidden;
  background: #fff;
  cursor: zoom-in;
}
.dig-image { padding: 0; width: 100%; }
.dig-image img { width: 100%; height: auto; display: block; }
.dig-columns--zoom { grid-template-columns: 1fr; }
.dig-columns--zoom .dig-image { cursor: zoom-out; }
.dig-image--none { display: grid; place-items: center; min-height: 200px; color: var(--ink-soft); cursor: default; }
.dig-text { display: flex; flex-direction: column; gap: 0.5rem; min-width: 0; }
.dig-text-head { display: flex; align-items: center; justify-content: space-between; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--ink-soft); }
.dig-text pre {
  margin: 0;
  flex: 1;
  padding: 0.875rem;
  background: var(--mist, #f5f7fa);
  border: 1px solid var(--line);
  border-radius: 8px;
  white-space: pre-wrap;
  word-break: break-word;
  font-family: inherit;
  font-size: 0.875rem;
  line-height: 1.6;
  color: var(--ink);
}
.dig-text mark { background: #fde68a; color: inherit; border-radius: 2px; padding: 0 1px; }
.dig-proof { margin: 0; font-size: 0.75rem; color: var(--ink-soft); }
.dig-drawer-enter-active, .dig-drawer-leave-active { transition: opacity 0.2s ease; }
.dig-drawer-enter-active .dig-drawer, .dig-drawer-leave-active .dig-drawer { transition: transform 0.25s ease; }
.dig-drawer-enter-from, .dig-drawer-leave-to { opacity: 0; }
.dig-drawer-enter-from .dig-drawer, .dig-drawer-leave-to .dig-drawer { transform: translateX(100%); }

@media (max-width: 900px) {
  .dig-body, .dig-columns { grid-template-columns: 1fr; }
  .dig-import { flex-direction: column; align-items: stretch; }
}
</style>
