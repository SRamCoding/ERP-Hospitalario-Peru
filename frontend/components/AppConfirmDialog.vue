<template>
  <Teleport to="body">
    <Transition name="appconf">
      <div v-if="estado.abierto" class="appconf-overlay" @click.self="responder(false)">
        <div ref="panel" class="appconf-panel" role="alertdialog" aria-modal="true"
             aria-labelledby="appconf-titulo" aria-describedby="appconf-mensaje" tabindex="-1">
          <div class="appconf-icono" :class="{ 'appconf-icono--peligro': estado.peligro }">
            <UIcon :name="estado.peligro ? 'i-heroicons-exclamation-triangle' : 'i-heroicons-question-mark-circle'" class="w-6 h-6" />
          </div>
          <div class="appconf-cuerpo">
            <h2 id="appconf-titulo" class="appconf-titulo">{{ estado.titulo }}</h2>
            <p id="appconf-mensaje" class="appconf-mensaje">{{ estado.mensaje }}</p>
            <template v-if="estado.modo === 'texto'">
              <textarea v-if="estado.multilinea" ref="campo" v-model="estado.valor" class="appconf-input" rows="3"
                        :placeholder="estado.placeholder" />
              <input v-else ref="campo" v-model="estado.valor" class="appconf-input" :type="estado.tipo"
                     :placeholder="estado.placeholder" :step="estado.tipo === 'number' ? 'any' : undefined" />
            </template>
          </div>
          <div class="appconf-acciones">
            <button type="button" class="appconf-btn appconf-btn--sec" @click="responder(false)">{{ estado.cancelar }}</button>
            <button ref="btnAceptar" type="button" class="appconf-btn"
                    :class="estado.peligro ? 'appconf-btn--peligro' : 'appconf-btn--pri'" @click="responder(true)">
              {{ estado.aceptar }}
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup lang="ts">
const { estado, responder } = useConfirmar()
const btnAceptar = ref<HTMLButtonElement | null>(null)
const campo = ref<HTMLInputElement | HTMLTextAreaElement | null>(null)

function onKey(e: KeyboardEvent) {
  if (!estado.value.abierto) return
  if (e.key === 'Escape') { e.preventDefault(); responder(false) }
  // En un textarea, Enter es salto de línea; se acepta con el botón o Ctrl+Enter.
  else if (e.key === 'Enter' && (!estado.value.multilinea || e.ctrlKey)) { e.preventDefault(); responder(true) }
}

watch(() => estado.value.abierto, async (abierto) => {
  if (abierto) {
    await nextTick()
    ;(estado.value.modo === 'texto' ? campo.value : btnAceptar.value)?.focus()
  }
})

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<style scoped>
/* Teleport a <body>: fuera de .app-shell, por eso los colores llevan respaldo. */
.appconf-overlay {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: grid;
  place-items: center;
  padding: 1rem;
  background: rgba(8, 27, 61, 0.45);
  backdrop-filter: blur(2px);
}
.appconf-panel {
  width: min(440px, 100%);
  background: #fff;
  border-radius: 16px;
  box-shadow: 0 24px 48px rgba(8, 27, 61, 0.25);
  padding: 1.5rem;
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 1rem 1rem;
  font-family: 'Poppins', 'Inter', system-ui, sans-serif;
  outline: none;
}
.appconf-icono {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: grid;
  place-items: center;
  background: #e9f7f9;
  color: #009eb2;
}
.appconf-icono--peligro { background: #fbeae7; color: #c13f2c; }
.appconf-titulo { margin: 0; font-size: 1.05rem; font-weight: 600; color: #081b3d; }
.appconf-mensaje { margin: 0.35rem 0 0; font-size: 0.9rem; line-height: 1.5; color: #58697d; }
.appconf-input {
  width: 100%;
  margin-top: 0.75rem;
  padding: 0.6rem 0.75rem;
  border: 1px solid #d5dee7;
  border-radius: 10px;
  font: inherit;
  font-size: 0.9rem;
  color: #081b3d;
  resize: vertical;
}
.appconf-input:focus { outline: none; border-color: #009eb2; box-shadow: 0 0 0 3px rgba(0, 158, 178, 0.18); }
.appconf-acciones { grid-column: 1 / -1; display: flex; justify-content: flex-end; gap: 0.625rem; margin-top: 0.25rem; }
.appconf-btn {
  border-radius: 10px;
  padding: 0.6rem 1.1rem;
  font-size: 0.875rem;
  font-weight: 500;
  font-family: inherit;
  cursor: pointer;
  border: 1px solid transparent;
  transition: background 0.15s ease, box-shadow 0.15s ease;
}
.appconf-btn--sec { background: #fff; border-color: #d5dee7; color: #081b3d; }
.appconf-btn--sec:hover { background: #f5f7fa; }
.appconf-btn--pri { background: #009eb2; color: #fff; }
.appconf-btn--pri:hover { background: #007e91; }
.appconf-btn--peligro { background: #c13f2c; color: #fff; }
.appconf-btn--peligro:hover { background: #9c3122; }
.appconf-btn:focus-visible { outline: none; box-shadow: 0 0 0 3px rgba(0, 158, 178, 0.35); }
.appconf-enter-active, .appconf-leave-active { transition: opacity 0.15s ease; }
.appconf-enter-active .appconf-panel, .appconf-leave-active .appconf-panel { transition: transform 0.15s ease; }
.appconf-enter-from, .appconf-leave-to { opacity: 0; }
.appconf-enter-from .appconf-panel, .appconf-leave-to .appconf-panel { transform: translateY(8px) scale(0.98); }
</style>
