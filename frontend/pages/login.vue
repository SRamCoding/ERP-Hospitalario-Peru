<script setup lang="ts">
definePageMeta({ layout: false })
useHead({ htmlAttrs: { class: 'admin-login-page' } })
useHead({ title: 'Acceso administrativo · ERP Hospitalario Central', link: [{ rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' }] })

const authStore = useAuthStore()
const route = useRoute()

const notices = computed(() => {
  const items: { type?: 'warning' | 'success'; text: string }[] = []
  if (route.query.aviso === 'logout_sin_confirmar') {
    items.push({
      type: 'warning',
      text: 'Se cerró la sesión en este navegador, pero el servidor no pudo confirmar la revocación. Si usaste un equipo compartido, cambia tu contraseña por seguridad.',
    })
  }
  if (route.query.aviso === 'password_cambiada') {
    items.push({ type: 'success', text: 'Tu contraseña se actualizó correctamente. Vuelve a iniciar sesión con tu nueva contraseña.' })
  }
  return items
})

const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')
const showPassword = ref(false)
// MFA (TOTP) es obligatorio para el panel admin -- ver backend/app/auth/
// router.py. `mfaState` no-null significa "la contraseña ya se validó,
// falta el segundo factor"; `setup` distingue la primera vez (hay que
// escanear el QR) de un login normal (solo pide el código).
const mfaState = ref<{ setup: boolean; qr: string | null; secret: string | null } | null>(null)
const mfaCode = ref('')
const rememberEmail = ref(false)
const info = ref<'recovery' | 'terms' | 'privacy' | null>(null)
const infoDialog = ref<HTMLDialogElement | null>(null)
const infoTitles = { recovery: 'Recuperar acceso', terms: 'Términos de uso', privacy: 'Privacidad' }
const storageKey = 'erp-admin-remembered-email'
onMounted(() => {
  try {
    const remembered = localStorage.getItem(storageKey)
    if (remembered) { email.value = remembered; rememberEmail.value = true }
  } catch { /* El acceso funciona también con almacenamiento bloqueado. */ }
})
watch(rememberEmail, (enabled) => {
  if (!enabled) { try { localStorage.removeItem(storageKey) } catch {} }
})
async function openInfo(kind: 'recovery' | 'terms' | 'privacy') {
  info.value = kind
  await nextTick()
  infoDialog.value?.showModal()
}

async function finalizarLogin() {
  try {
    if (rememberEmail.value) localStorage.setItem(storageKey, email.value)
    else localStorage.removeItem(storageKey)
  } catch { /* No impedir el inicio de sesión por almacenamiento local. */ }
  // Punto único de "login realmente completo": lo llaman tanto signIn() (sin
  // MFA) como verificarMfa() (segundo factor ya validado) -- el toast va acá
  // para no disparar antes de tiempo cuando todavía falta el código TOTP.
  useToast().add({
    title: 'Login exitoso',
    description: `${roleLabel(authStore.user?.role)} — bienvenido, ${authStore.user?.name}`,
    color: 'success',
  })
  await navigateTo(authStore.panelRoute)
}

async function signIn() {
  if (loading.value) return
  loading.value = true
  error.value = ''
  try {
    const response = await authStore.login({ email: email.value, password: password.value, panel: 'admin' })
    if (response.mfa_required) {
      mfaState.value = {
        setup: !!response.mfa_setup,
        qr: response.qr_png_base64 || null,
        secret: response.secret || null,
      }
    } else {
      await finalizarLogin()
    }
  } catch (e: any) {
    error.value = apiErr(e, 'No pudimos validar tus credenciales. Inténtalo nuevamente.')
  } finally {
    loading.value = false
  }
}

async function verificarMfa() {
  if (loading.value) return
  loading.value = true
  error.value = ''
  try {
    await authStore.mfaVerify(mfaCode.value)
    await finalizarLogin()
  } catch (e: any) {
    error.value = apiErr(e, 'Código incorrecto o expirado.')
    mfaCode.value = ''
  } finally {
    loading.value = false
  }
}

function volverAlPaso1() {
  mfaState.value = null
  mfaCode.value = ''
  error.value = ''
}
</script>

<template>
  <main class="admin-access">
    <AdminLoginScene />
    <section class="access-side" aria-labelledby="access-title">
      <svg class="network-background" viewBox="0 0 680 940" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
        <defs><pattern id="admin-grid" width="64" height="64" patternUnits="userSpaceOnUse"><path d="M64 0H0V64" fill="none" stroke="white" stroke-opacity=".2" /></pattern></defs>
        <rect width="680" height="940" fill="url(#admin-grid)" />
        <g fill="none" stroke="#fff" stroke-opacity=".46"><path d="M0 110Q180 -80 390 85T680 30M0 420Q180 145 420 235T680 160M0 720Q120 490 380 565T680 710M0 920Q230 710 480 840T680 865M40 0Q135 380 45 940M235 0Q130 340 360 940M490 0Q410 340 620 940M660 0Q490 370 660 940"/><path d="M0 200L680 570M0 590L680 100M0 850L680 415"/></g>
        <g fill="#efffff"><circle v-for="(p,i) in [[48,70],[105,42],[224,25],[342,28],[548,90],[660,183],[22,408],[178,299],[383,237],[657,455],[55,640],[343,574],[660,723],[48,900],[371,868]]" :key="i" :cx="p[0]" :cy="p[1]" r="4" /></g>
      </svg>
      <div class="platform-status"><span aria-hidden="true" />Plataforma central</div>
      <div class="access-card">
        <div class="portal-label">ERP Hospitalario &middot; Administraci&#243;n central</div>
        <template v-if="!mfaState">
          <h2 id="access-title">Inicia sesión</h2><p class="access-intro">Accede al panel administrativo</p>
          <form :aria-busy="loading" @submit.prevent="signIn">
            <p v-for="(notice,i) in notices" :key="i" class="notice" :class="{success:notice.type === 'success'}" role="status">{{ notice.text }}</p>
            <div class="field-group"><label for="admin-email">Correo electrónico</label><div class="field-shell email-shell"><UIcon name="i-heroicons-envelope" aria-hidden="true" /><input id="admin-email" v-model="email" type="email" autocomplete="username" inputmode="email" spellcheck="false" autocapitalize="none" placeholder="admin@erp-hospitalario.pe" required :disabled="loading" /></div></div>
            <div class="field-group password-group"><label for="admin-password">Contraseña</label><div class="field-shell"><UIcon name="i-heroicons-lock-closed" aria-hidden="true" /><input id="admin-password" v-model="password" :type="showPassword ? 'text' : 'password'" autocomplete="current-password" placeholder="•••••••••" required :disabled="loading" /><button class="password-toggle" type="button" :aria-label="showPassword ? 'Ocultar contraseña' : 'Mostrar contraseña'" :aria-pressed="showPassword" @click="showPassword = !showPassword"><UIcon :name="showPassword ? 'i-heroicons-eye-slash' : 'i-heroicons-eye'" aria-hidden="true" /></button></div></div>
            <div class="form-options"><label class="remember" title="Recuerda solo tu correo en este dispositivo, nunca tu contraseña ni la sesión."><input v-model="rememberEmail" type="checkbox" :disabled="loading" />Recordarme<span class="sr-only">: guardar solo el correo en este dispositivo</span></label><button type="button" class="text-link" @click="openInfo('recovery')">¿Olvidaste tu contraseña?</button></div>
            <p v-if="error" class="notice error" role="alert">{{ error }}</p>
            <button class="sign-in" type="submit" :disabled="loading"><span>{{ loading ? 'Ingresando…' : 'Iniciar sesión' }}</span><UIcon :name="loading ? 'i-heroicons-arrow-path' : 'i-heroicons-arrow-right'" :class="{ spinning: loading }" aria-hidden="true" /></button>
          </form>
        </template>

        <template v-else>
          <h2 id="access-title">Verificación en dos pasos</h2>
          <p class="mfa-copy">{{ mfaState.setup ? 'Escanea el código con tu app de autenticación (Google Authenticator, Authy, etc.)' : 'Ingresa el código de 6 dígitos de tu app de autenticación.' }}</p>
          <form :aria-busy="loading" @submit.prevent="verificarMfa">
            <div v-if="mfaState.setup" class="mfa-setup">
              <div class="mfa-qr-frame">
                <img v-if="mfaState.qr" class="mfa-qr" :src="`data:image/png;base64,${mfaState.qr}`" alt="Código QR para configurar la app de autenticación" width="160" height="160" />
              </div>
              <p class="mfa-secret-label">¿No puedes escanear? Ingresa este código manualmente:</p>
              <code class="mfa-secret">{{ mfaState.secret }}</code>
            </div>
            <div class="field-group password-group">
              <label for="mfa-code">Código de verificación</label>
              <div class="field-shell"><UIcon name="i-heroicons-device-phone-mobile" aria-hidden="true" /><input id="mfa-code" v-model="mfaCode" type="text" inputmode="numeric" pattern="\d{6}" maxlength="6" autocomplete="one-time-code" placeholder="000000" required :disabled="loading" /></div>
            </div>
            <p v-if="error" class="notice error" role="alert">{{ error }}</p>
            <button class="sign-in" type="submit" :disabled="loading || mfaCode.length !== 6"><span>{{ loading ? 'Verificando…' : 'Verificar y continuar' }}</span><UIcon :name="loading ? 'i-heroicons-arrow-path' : 'i-heroicons-arrow-right'" :class="{ spinning: loading }" aria-hidden="true" /></button>
            <button type="button" class="text-link mfa-back" @click="volverAlPaso1">Volver</button>
          </form>
        </template>
        <div class="help-line"><span>¿Necesitas ayuda? <a href="https://atencionalcliente.techquk.com/" target="_blank" rel="noopener noreferrer">Contacta a soporte</a></span></div>
        <div class="security-message"><UIcon name="i-heroicons-lock-closed" aria-hidden="true" /><span>Conexión segura</span></div>
      </div>
      <footer class="access-footer"><span>© {{ new Date().getFullYear() }} ERP Hospitalario Central</span><span aria-hidden="true">·</span><button type="button" @click="openInfo('terms')">Términos de uso</button><span aria-hidden="true">·</span><button type="button" @click="openInfo('privacy')">Privacidad</button></footer>
    </section>
    <dialog ref="infoDialog" class="access-dialog" @click="($event.target === infoDialog) && infoDialog?.close()"><div v-if="info"><h2>{{ infoTitles[info] }}</h2><p v-if="info === 'recovery'">Para recuperar tu acceso administrativo, contacta con soporte y solicita el procedimiento de recuperación. No compartas tu contraseña.</p><p v-else>Solicita a la administración la versión vigente de {{ info === 'terms' ? 'los términos de uso' : 'la política de privacidad' }} de esta plataforma.</p><a href="https://atencionalcliente.techquk.com/" target="_blank" rel="noopener noreferrer">Contactar a soporte ↗</a><button type="button" class="dialog-close" autofocus @click="infoDialog?.close()">Cerrar</button></div></dialog>
  </main>
</template>

<style scoped src="~/assets/css/admin-login.css"></style>
