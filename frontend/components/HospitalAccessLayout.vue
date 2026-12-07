<script setup lang="ts">
const props = defineProps<{ panel: 'app' | 'sigarh' }>()
const { hospital, pending, brandingError, tenantId, refreshBranding } = useHospitalBranding()
const logoFailed = ref(false)
watch(() => hospital.value?.logo_url, () => { logoFailed.value = false })
const isSigarh = computed(() => props.panel === 'sigarh')
const activeSlide = ref(0)
const paused = ref(false)
const reducedMotion = ref(false)
const hovering = ref(false)
const focused = ref(false)
const slides = computed(() => isSigarh.value ? [
  { title: 'Un gran equipo empieza con personas.', text: 'Un espacio para conectar y organizar el trabajo de cada día.', image: '/access/team.jpg', alt: 'Profesionales colaborando en un espacio de trabajo', icon: 'i-heroicons-user-group', badge: 'Personas y organización' },
  { title: 'Más coordinación. Más tiempo para cuidar.', text: 'La información de tu equipo, al alcance de tu jornada.', image: '/landing/hero-equipo.jpg', alt: 'Profesionales de salud en un hospital', icon: 'i-heroicons-calendar-days', badge: 'Tu jornada, conectada' },
  { title: 'Juntos hacemos la diferencia.', text: 'Cada persona aporta al bienestar de nuestra comunidad.', image: '/access/doctor.jpg', alt: 'Profesional de salud', icon: 'i-heroicons-heart', badge: 'Compromiso compartido' },
] : [
  { title: 'Detrás de cada atención, estás tú.', text: 'Tu espacio de trabajo para acompañar cada etapa del cuidado.', image: '/access/doctor.jpg', alt: 'Profesional de salud', icon: 'i-heroicons-heart', badge: 'Atención con propósito' },
  { title: 'La información que conecta el cuidado.', text: 'Una visión compartida para la atención de nuestros pacientes.', image: '/landing/consulta.jpg', alt: 'Profesional durante una consulta', icon: 'i-heroicons-document-text', badge: 'Continuidad en la atención' },
  { title: 'Cuidar mejor es un trabajo en equipo.', text: 'Personas y servicios conectados en un mismo lugar.', image: '/access/team.jpg', alt: 'Profesionales colaborando', icon: 'i-heroicons-user-group', badge: 'Un hospital conectado' },
])
let slideTimer: ReturnType<typeof setInterval> | undefined
let motionQuery: MediaQueryList | undefined
const updateMotion = () => { reducedMotion.value = motionQuery?.matches ?? false }
function selectSlide(index: number) { activeSlide.value = index; paused.value = true }
onMounted(() => {
  motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)')
  updateMotion()
  motionQuery.addEventListener('change', updateMotion)
  slideTimer = setInterval(() => {
    if (!paused.value && !reducedMotion.value && !hovering.value && !focused.value && !document.hidden) activeSlide.value = (activeSlide.value + 1) % slides.value.length
  }, 6000)
})
onUnmounted(() => { clearInterval(slideTimer); motionQuery?.removeEventListener('change', updateMotion) })
const name = computed(() => pending.value ? 'Cargando hospital…' : brandingError.value ? 'Acceso institucional' : hospital.value?.name || 'Portal hospitalario')
const initials = computed(() => (hospital.value?.name || 'Hospital').split(/\s+/).filter(Boolean).slice(0, 2).map(w => w[0]).join('').toUpperCase())
const otherPanel = computed(() => ({ path: isSigarh.value ? '/app/login' : '/sigarh/login', query: tenantId.value ? { tenant: tenantId.value } : {} }))
const home = computed(() => ({ path: '/', query: tenantId.value ? { tenant: tenantId.value } : {} }))
useHead({ title: computed(() => `${isSigarh.value ? 'SIGARH' : 'App'} · ${hospital.value?.name || 'Acceso hospitalario'}`),
  link: [{ rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' }] })
</script>
<template>
  <main class="hospital-access" :class="{ 'hospital-access--sigarh': isSigarh }">
    <section class="identity-panel" aria-label="Identidad del hospital">
      <NuxtLink :to="home" class="back-link"><UIcon name="i-heroicons-arrow-up-left" aria-hidden="true" /> Volver al hospital</NuxtLink>
      <div class="identity-content">
        <div class="hospital-mark" :aria-busy="pending">
          <img v-if="!pending && hospital?.logo_url && !logoFailed" :src="hospital.logo_url" :alt="`Logo de ${hospital.name}`" @error="logoFailed = true" />
          <span v-else class="hospital-initials" aria-hidden="true">{{ pending ? '…' : initials }}</span>
        </div>
        <p class="eyebrow">{{ isSigarh ? 'Gestión institucional' : 'Atención hospitalaria' }}</p>
        <h1>{{ name }}</h1>
        <section class="access-carousel" aria-label="Conoce tu espacio de trabajo" aria-roledescription="carrusel" @mouseenter="hovering = true" @mouseleave="hovering = false" @focusin="focused = true" @focusout="focused = false">
          <div class="slide-stage">
            <Transition name="story" mode="out-in">
              <div :key="activeSlide" class="story-slide" role="group" aria-roledescription="diapositiva" :aria-label="`${activeSlide + 1} de ${slides.length}`">
                <div class="story-photo"><img :src="slides[activeSlide].image" :alt="slides[activeSlide].alt" width="1000" height="667" /><span class="story-badge"><UIcon :name="slides[activeSlide].icon" />{{ slides[activeSlide].badge }}</span></div>
                <div class="story-copy"><h2>{{ slides[activeSlide].title }}</h2><p>{{ slides[activeSlide].text }}</p></div>
              </div>
            </Transition>
          </div>
          <div class="slide-controls"><button v-for="(slide, index) in slides" :key="slide.title" :class="['slide-dot', { selected: activeSlide === index }]" :aria-label="`Mostrar mensaje ${index + 1}: ${slide.title}`" :aria-current="activeSlide === index ? 'true' : undefined" @click="selectSlide(index)" /><button v-if="!reducedMotion" class="slide-pause" :aria-label="paused ? 'Reanudar mensajes' : 'Pausar mensajes'" @click="paused = !paused"><UIcon :name="paused ? 'i-heroicons-play' : 'i-heroicons-pause'" /></button></div>
        </section>
      </div>
      <div class="identity-footer"><span class="identity-dot" /> Plataforma de gestión hospitalaria <span v-if="hospital?.hospital_level">· {{ hospital.hospital_level }}</span></div>
    </section>
    <section class="access-panel" :aria-label="isSigarh ? 'Acceso a SIGARH' : 'Acceso a App'">
      <div class="access-top"><span class="panel-tag"><UIcon :name="isSigarh ? 'i-heroicons-squares-2x2' : 'i-heroicons-heart'" aria-hidden="true" />{{ isSigarh ? 'SIGARH' : 'APP HOSPITALARIA' }}</span><span>Acceso institucional</span></div>
      <div class="access-form">
        <div v-if="brandingError" class="branding-notice" role="alert">No se pudo cargar el hospital. <button type="button" @click="refreshBranding()">Reintentar</button></div>
        <div v-else-if="hospital && !hospital.is_active" class="branding-notice" role="alert">El acceso a este hospital está desactivado.</div>
        <slot />
        <NuxtLink v-if="tenantId && !brandingError" class="other-access" :to="otherPanel">{{ isSigarh ? 'Ir a App hospitalaria' : 'Ir a SIGARH' }}<UIcon name="i-heroicons-arrow-right" aria-hidden="true" /></NuxtLink>
      </div>
      <footer><UIcon name="i-heroicons-lock-closed" aria-hidden="true" /><span>Uso exclusivo del personal autorizado · {{ new Date().getFullYear() }}</span></footer>
    </section>
  </main>
</template>
<style scoped>
.hospital-access { --ink:#243a35; --ink-soft:#6f7e78; --teal:#287953; --teal-dark:#1e6041; --teal-soft:#eaf5ee; --paper:#fff; --line:#dfe9e2; --radius:12px; --radius-lg:20px; display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); min-height:100dvh; background:#fff; color:var(--ink); font-family:'Poppins','Inter',sans-serif; }
.hospital-access:not(.hospital-access--sigarh) { --ink:#263c46; --ink-soft:#687d83; --teal:#287d83; --teal-dark:#20676c; --teal-soft:#e9f4f4; --line:#dfe9eb; }
.identity-panel { display:flex; flex-direction:column; justify-content:space-between; padding:40px clamp(28px,5.5vw,90px); background:linear-gradient(145deg,var(--teal-soft),#f7faf8 75%); border-right:1px solid var(--line); }
.back-link { display:inline-flex; align-items:center; gap:9px; align-self:flex-start; font-size:12px; color:var(--ink-soft); text-decoration:none; }
.back-link span { width:16px; height:16px; }
.identity-content { padding:55px 0; max-width:500px; }
.hospital-mark { width:130px; height:106px; display:grid; place-items:center; background:white; border:1px solid var(--line); border-radius:22px; padding:16px; box-shadow:0 8px 26px #264a3510; }
.hospital-mark img { width:100%; height:100%; object-fit:contain; }
.hospital-initials { color:var(--teal); font-weight:500; font-size:34px; letter-spacing:-.05em; }
.eyebrow { margin:30px 0 14px; color:var(--teal); font-size:11px; font-weight:500; letter-spacing:.12em; text-transform:uppercase; }
h1 { font-size:clamp(30px,3.3vw,48px); line-height:1.2; letter-spacing:-.035em; font-weight:500; overflow-wrap:anywhere; margin:0; }
.identity-description { max-width:350px; color:var(--ink-soft); font-size:15px; line-height:1.9; margin:20px 0 32px; }
.feature-list { display:grid; gap:20px; border-top:1px solid var(--line); padding-top:28px; }
.feature { display:flex; gap:15px; align-items:center; }
.feature-icon { flex:none; display:grid; place-items:center; width:43px; height:43px; color:var(--teal); border:1px solid var(--line); border-radius:13px; background:#ffffffa6; }
.feature-icon span { width:20px; height:20px; }
.feature h2 { margin:0 0 4px; font-size:13px; font-weight:500; letter-spacing:0; }
.feature p { margin:0; color:var(--ink-soft); font-size:11px; line-height:1.7; }
.identity-footer { display:flex; align-items:center; flex-wrap:wrap; gap:8px; color:var(--ink-soft); font-size:10px; }
.identity-dot { width:6px; height:6px; border-radius:50%; background:var(--teal); }
.access-panel { display:flex; flex-direction:column; padding:40px clamp(24px,5vw,80px) 28px; min-width:0; }
.access-top { display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:12px; color:var(--ink-soft); font-size:10px; }
.panel-tag { display:flex; align-items:center; gap:7px; padding:8px 11px; border:1px solid var(--line); border-radius:8px; color:var(--teal); font-size:10px; letter-spacing:.04em; font-weight:500; }
.panel-tag span { width:16px; height:16px; }
.access-form { margin:auto; padding:45px 0; width:100%; max-width:420px; }
.other-access { display:flex; align-items:center; justify-content:center; gap:9px; color:var(--teal); font-size:12px; margin-top:26px; text-decoration:none; }
.other-access span { width:15px; height:15px; }
.branding-notice { padding:12px; margin-bottom:18px; border-radius:10px; background:#fff5e7; color:#825715; font-size:12px; line-height:1.6; }
.branding-notice button { text-decoration:underline; margin-left:6px; cursor:pointer; }
footer { display:flex; align-items:center; justify-content:center; gap:8px; font-size:10px; color:var(--ink-soft); text-align:center; }
footer > span:first-child { width:13px; height:13px; flex:none; }
.hospital-access :deep(.login-card) { border:0; border-radius:0; padding:0; box-shadow:none; max-width:100%; background:transparent; font-family:inherit; animation:none; }
.hospital-access :deep(.login-card h2) { color:var(--ink); font-size:29px; font-weight:500; line-height:1.3; letter-spacing:-.03em; }
.hospital-access :deep(.login-card .intro) { font-size:13px; line-height:1.8; margin:12px 0 30px; color:var(--ink-soft); }
.hospital-access :deep(.login-card label) { font-size:12px; font-weight:500; }
.hospital-access :deep(.login-card input) { height:50px; background:#fafcfb; border-color:var(--line); border-radius:10px; padding-left:44px; font-family:inherit; font-size:13px; }
.hospital-access :deep(.login-card .input-icon) { left:15px; width:18px; height:18px; color:var(--ink-soft); }
.hospital-access :deep(.login-card .toggle-btn) { color:var(--ink-soft); }
.hospital-access :deep(.login-card .toggle-btn span) { width:19px; height:19px; }
.hospital-access :deep(.login-card .label-row a) { font-size:10px; color:var(--teal); }
.hospital-access :deep(.login-card .submit) { height:49px; border-radius:10px; background:var(--teal); font-size:13px; font-weight:500; }
.hospital-access :deep(.login-card .submit:hover:not(:disabled)) { background:var(--teal-dark); }
.hospital-access :deep(.login-card .help) { font-size:11px; margin-top:22px; }
.hospital-access :deep(.login-card .help a) { color:var(--teal); }
.hospital-access :deep(.security-row) { display:none; }
.hospital-access :deep(a:focus-visible),.hospital-access :deep(button:focus-visible) { outline:2px solid var(--teal); outline-offset:4px; }
@media(max-width:800px) { .hospital-access { grid-template-columns:1fr; } .identity-panel { padding:22px 24px; border-right:0; border-bottom:1px solid var(--line); } .identity-content { display:grid; grid-template-columns:64px 1fr; gap:0 16px; max-width:none; padding:24px 0 4px; align-items:center; } .hospital-mark { width:64px; height:64px; border-radius:15px; padding:8px; grid-row:1/3; } .hospital-initials { font-size:23px; } .eyebrow { margin:0 0 5px; font-size:9px; } h1 { font-size:25px; line-height:1.3; } .identity-description,.feature-list,.identity-footer { display:none; } .access-panel { padding:24px; } .access-form { padding:35px 0; } .access-top { max-width:420px; width:100%; margin:auto; } footer { margin-bottom:8px; } }
@media(prefers-reduced-motion:reduce) { .hospital-access :deep(*) { animation:none!important; transition:none!important; } }
.hospital-access { --ink:#34304a; --ink-soft:#817a91; --teal:#805a87; --teal-dark:#65436d; --teal-soft:#f3edf5; --line:#e6deeb; grid-template-columns:minmax(0,43fr) minmax(0,57fr); }
.hospital-access:not(.hospital-access--sigarh) { --ink:#29344b; --ink-soft:#788398; --teal:#5067ab; --teal-dark:#3b508d; --teal-soft:#edf1fa; --line:#dde3f0; }
.identity-panel { background:var(--teal); color:white; padding:28px clamp(24px,4vw,65px); border:0; }
.back-link { color:#ffffffc7; font-size:11px; }
.identity-content { max-width:510px; width:100%; margin:auto; padding:30px 0; display:grid; grid-template-columns:60px 1fr; gap:0 16px; align-items:center; }
.hospital-mark { width:60px; height:60px; border-radius:15px; padding:7px; grid-row:1 / 3; box-shadow:none; }
.hospital-initials { font-size:23px; }
.eyebrow { font-size:9px; color:#ffffffb8; margin:0 0 5px; letter-spacing:.12em; }
h1 { font-size:22px; line-height:1.3; letter-spacing:-.02em; }
.access-carousel { grid-column:1 / -1; min-width:0; margin-top:34px; }
.slide-stage { min-height:415px; }
.story-photo { position:relative; margin:0 22px; }
.story-photo img { display:block; width:100%; height:265px; object-fit:cover; object-position:center 35%; border-radius:55px 22px 55px 22px; background:#ffffff20; }
.story-badge { position:absolute; bottom:18px; left:-22px; display:flex; gap:10px; align-items:center; background:white; color:var(--teal-dark); padding:14px 17px; border-radius:13px; box-shadow:0 12px 28px #242c471a; font-size:11px; font-weight:500; max-width:calc(100% + 15px); }
.story-badge .iconify { width:24px; height:24px; flex:none; }
.story-copy { padding:26px 0 0; text-align:center; }
.story-copy h2 { color:white; font-size:clamp(23px,2vw,31px); line-height:1.28; font-weight:500; letter-spacing:-.025em; min-height:80px; }
.story-copy p { margin:10px auto 0; color:#ffffffcf; font-size:12px; line-height:1.8; max-width:365px; min-height:44px; }
.slide-controls { display:flex; align-items:center; justify-content:center; gap:7px; margin-top:22px; }
.slide-dot { position:relative; width:23px; height:30px; border:0; background:transparent; cursor:pointer; }
.slide-dot::after { content:''; position:absolute; inset:11px 7px; background:#ffffff55; border-radius:8px; transition:all .25s; }
.slide-dot.selected { width:40px; }
.slide-dot.selected::after { inset-inline:3px; background:white; }
.slide-pause { display:grid; place-items:center; width:30px; height:30px; background:#ffffff18; border:1px solid #ffffff40; border-radius:50%; color:white; margin-left:8px; cursor:pointer; }
.slide-pause .iconify { width:13px; height:13px; }
.identity-panel :is(a,button):focus-visible { outline:2px solid white; outline-offset:4px; }
.identity-footer { justify-content:center; color:#ffffffa8; font-size:9px; }
.identity-dot { background:#ffffff99; }
.access-panel { padding:0 0 25px; }
.access-top { padding:18px 32px; min-height:65px; background:var(--teal-soft); color:var(--teal-dark); }
.panel-tag { border:0; font-size:11px; padding:0; }
.access-form { max-width:460px; padding:45px 30px; }
.hospital-access :deep(.login-card h2) { font-size:32px; text-align:center; }
.hospital-access :deep(.login-card .intro) { text-align:center; margin-bottom:32px; }
.hospital-access :deep(.login-card input) { height:54px; background:white; border-radius:12px; }
.hospital-access :deep(.login-card .submit) { height:52px; border-radius:28px; margin-top:8px; }
.other-access { padding-top:23px; margin-top:24px; border-top:1px solid var(--line); }
.access-panel footer { padding:20px 24px 0; border-top:1px solid var(--line); }
.story-enter-active,.story-leave-active { transition:opacity .3s,transform .3s; }
.story-enter-from { opacity:0; transform:translateX(20px); }
.story-leave-to { opacity:0; transform:translateX(-20px); }
@media(min-width:801px) and (max-height:800px) { .identity-content { padding:20px 0; } .access-carousel { margin-top:22px; } .story-photo img { height:215px; } .slide-stage { min-height:365px; } .story-copy h2 { font-size:25px; min-height:65px; } .slide-controls { margin-top:10px; } }
@media(max-width:800px) {
 .hospital-access { grid-template-columns:1fr; }
 .identity-panel { padding:20px 24px; }
 .identity-content { max-width:540px; padding:20px 0 0; grid-template-columns:48px 1fr; gap:0 12px; }
 .hospital-mark { width:48px; height:48px; border-radius:12px; }
 h1 { font-size:20px; } .eyebrow { font-size:8px; }
 .access-carousel { margin-top:20px; }
 .story-slide { display:grid; grid-template-columns:110px 1fr; gap:18px; align-items:center; }
 .story-photo { margin:0; } .story-photo img { height:115px; border-radius:25px 12px; }
 .story-badge { display:none; } .story-copy { padding:0; text-align:left; }
 .story-copy h2 { min-height:0; font-size:20px; line-height:1.3; }
 .story-copy p { min-height:0; margin:8px 0 0; font-size:10px; line-height:1.6; }
 .slide-stage { min-height:130px; } .slide-controls { margin-top:6px; }
 .access-top { max-width:none; padding:15px 24px; min-height:52px; }
 .access-form { padding:30px 24px; }
 .hospital-access :deep(.login-card h2) { font-size:27px; }
}
</style>
