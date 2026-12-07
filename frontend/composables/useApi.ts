const METODOS_MUTANTES = new Set(['POST', 'PUT', 'PATCH', 'DELETE'])

// Cache en memoria del modulo (vive mientras dure la pestaña, se pierde al
// recargar) para catalogos casi-estaticos (especialidades, servicios,
// motivos, dependencias, etc.) que hoy se piden de nuevo en CADA pantalla
// que los necesita, sin ningun reuso -- useApi() no usa useFetch/
// useAsyncData de Nuxt, asi que no hay cache automatico.
type _EntradaCache = { valor: any; expira: number }
const _cacheGet = new Map<string, _EntradaCache>()
let _revisionCache = 0

// La clave incluye usuario y "generacion" de sesion (se incrementa en cada
// clearSession(), ver auth.store.ts) ademas de tenant+endpoint -- sin esto,
// cambiar de cuenta en la misma pestaña sin recargar podia reusar una
// respuesta cacheada de la sesion ANTERIOR mientras durara el TTL, porque
// la clave solo distinguia hospital+ruta, nunca quien preguntaba.
function _claveCache(endpoint: string, tenant: string | null, usuarioId: string | null, generacion: number): string {
  return `${usuarioId || ''}#${generacion}::${tenant || ''}::${endpoint}`
}

/** Limpia TODO el cache de useApi() -- se llama desde clearSession() en
 * auth.store.ts (login, logout, cambio de cuenta, sesion revocada) para
 * que ninguna respuesta de la sesion anterior sobreviva a la siguiente. */
export function limpiarCacheApi() {
  _revisionCache++
  _cacheGet.clear()
}

// Rutas de catalogo de solo-lectura que se auto-cachean en GET sin que
// cada pantalla tenga que pedirlo con `{ cache: true }` -- son datos que
// casi no cambian (especialidades, servicios, dependencias, etc.) y se
// piden desde selectores en muchas pantallas distintas. IMPORTANTE: estas
// MISMAS rutas base tambien las usan las pantallas de Mantenimiento para
// editar esos catalogos -- por eso toda escritura (POST/PUT/PATCH/DELETE)
// a una ruta que matchea uno de estos prefijos invalida el cache de ESE
// prefijo (ver `_invalidarCachePorEscritura`), para que la pantalla de
// mantenimiento vea su propio cambio de inmediato en vez de quedarse con
// la lista vieja hasta que expire el TTL.
const _PREFIJOS_CATALOGO = [
  '/sigarh/rrhh/especialidades',
  '/sigarh/rrhh/motivos-justificacion',
  '/sigarh/rrhh/empleados/catalogos',
  '/sigarh/rrhh/ubigeo',
  '/sigarh/mantenimiento/departamentos',
  '/sigarh/mantenimiento/dependencias',
  '/sigarh/mantenimiento/grupos-ocupacionales',
  '/sigarh/mantenimiento/niveles-remunerativos',
  '/sigarh/mantenimiento/profesiones',
  '/sigarh/mantenimiento/horarios-guardia',
  '/sigarh/mantenimiento/actividades',
  '/sigarh/mantenimiento/personal-catalogo',
  '/sigarh/config-financiera/personal-catalogo',
  '/sigarh/config-financiera/seguros-catalogo',
  '/sigarh/infraestructura/catalogos',
  '/app/admision/ubigeo',
  '/app/consulta-externa/programacion-medica/especialidades',
  '/app/consulta-externa/programacion-medica/servicios',
  '/app/farmacia/catalogos',
]

function _prefijoCatalogo(endpoint: string): string | null {
  const sinQuery = endpoint.split('?')[0] || ''
  return _PREFIJOS_CATALOGO.find(p => sinQuery === p || sinQuery.startsWith(`${p}/`)) || null
}

function _invalidarCachePorEscritura(endpoint: string, tenant: string | null) {
  // Invalida tambien GET pendientes anteriores a la escritura.
  _revisionCache++
  const prefijo = _prefijoCatalogo(endpoint)
  if (!prefijo) return
  const sufijo = `::${tenant || ''}::${prefijo}`
  for (const k of _cacheGet.keys()) {
    if (k.includes(sufijo)) _cacheGet.delete(k)
  }
}

export const useApi = () => {
  const authStore = useAuthStore()
  const config = useRuntimeConfig()

  // En SSR, config.public.apiUrl suele ser una ruta relativa (p.ej. "/api")
  // que Apache proxea al backend; Nitro no tiene ese origen de navegador para
  // resolverla, así que en servidor se usa la URL absoluta directa al backend.
  const baseUrl = import.meta.server ? config.internalApiUrl : config.public.apiUrl

  const api = async <T = any>(endpoint: string, options: any = {}): Promise<T> => {
    const explicitTenant = typeof options.tenant === 'string' && options.tenant.trim()
      ? options.tenant.trim()
      : null
    const { tenant: _tenant, cache: usarCache, cacheTtl, ...fetchOptions } = options
    const metodo = (fetchOptions.method || 'GET').toUpperCase()

    const tenantEfectivo = explicitTenant || (authStore.user?.tenant_id as string | undefined) || null
    const identidad = () => JSON.stringify([
      authStore.user?.id, authStore.user?.panel, authStore.user?.tenant_id,
      authStore.sessionGeneration, authStore.user?.active_modules,
    ])
    const identidadInicial = identidad()
    const revisionInicial = _revisionCache
    const sesionVigente = () => identidad() === identidadInicial
    // Solo se cachea en cliente: en SSR el Map de modulo vive en el proceso
    // de Nitro y se comparte entre requests de usuarios DISTINTOS -- cachear
    // ahi arriesgaria devolver la respuesta de un usuario a otro.
    const esCache = import.meta.client && !!authStore.user && !fetchOptions.headers && metodo === 'GET' && (usarCache || _prefijoCatalogo(endpoint) !== null)
    const claveCache = esCache
      ? _claveCache(endpoint, tenantEfectivo, identidadInicial, authStore.sessionGeneration)
      : null
    if (claveCache) {
      const entrada = _cacheGet.get(claveCache)
      if (entrada && entrada.expira > Date.now()) {
        return entrada.valor as T
      }
    }
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      // La sesión viaja en la cookie httpOnly del panel (ver
      // backend/app/auth/router.py), no en un header manual -- por eso
      // `credentials: 'include'` más abajo, no un Authorization aquí.
      ...(METODOS_MUTANTES.has(metodo) && { 'X-CSRF-Token': leerCsrfToken() || '' }),
      ...((explicitTenant || authStore.user?.tenant_id) && {
        'X-Tenant-ID': explicitTenant || authStore.user?.tenant_id as string,
      }),
      ...(authStore.user?.panel && { 'X-Panel': authStore.user.panel }),
      ...options.headers,
    }

    // Un 401 en /auth/login o /auth/refresh es un rechazo normal de credenciales
    // o de un refresh token vencido, no una sesión activa que expiró a mitad de
    // uso: no debe disparar logout ni redirigir, sino dejar que la propia
    // pantalla de login muestre el mensaje de error.
    const esLlamadaDeAuth = endpoint.startsWith('/auth/login') || endpoint.startsWith('/auth/refresh')

    const guardarSiAplica = (valor: T): T => {
      if (!sesionVigente()) throw new Error('La sesion cambio durante la solicitud')
      if (METODOS_MUTANTES.has(metodo)) {
        _invalidarCachePorEscritura(endpoint, tenantEfectivo)
      }
      if (claveCache && revisionInicial === _revisionCache) {
        _cacheGet.set(claveCache, { valor, expira: Date.now() + (cacheTtl ?? 60000) })
      }
      return valor
    }
    if (METODOS_MUTANTES.has(metodo)) {
      _invalidarCachePorEscritura(endpoint, tenantEfectivo)
    }

    try {
      const resultado = await $fetch<T>(`${baseUrl}${endpoint}`, {
        ...fetchOptions,
        credentials: 'include',
        headers,
      })
      return guardarSiAplica(resultado)
    } catch (error: any) {
      if (!sesionVigente()) throw error
      if (error?.response?.status === 401 && !esLlamadaDeAuth) {
        const resultado = await authStore.refresh()
        if (resultado === 'ok') {
          // El refresh rota la cookie csrf_token (ver _set_csrf_cookie en
          // el backend) -- reusar el header CSRF armado ANTES de refrescar
          // reenvia un valor ya vencido, y el reintento moriria con 403 en
          // vez de la mutacion real. Se reconstruye con el valor actual.
          const headersReintento = {
            ...headers,
            ...(METODOS_MUTANTES.has(metodo) && { 'X-CSRF-Token': leerCsrfToken() || '' }),
          }
          const reintento = await $fetch<T>(`${baseUrl}${endpoint}`, {
            ...fetchOptions,
            credentials: 'include',
            headers: headersReintento,
          })
          return guardarSiAplica(reintento)
        }
        // 'error' (red, timeout, 5xx) no es un rechazo de sesión: forzar
        // logout aca anulaba la proteccion de refresh() contra caidas
        // temporales -- el token de acceso sigue siendo el mismo de antes,
        // esta peticion puntual falla, pero la sesion local se conserva
        // para que el usuario pueda seguir trabajando o reintentar.
        if (resultado === 'invalid') {
          const panel = authStore.user?.panel
          authStore.logout()
          await navigateTo(panel === 'sigarh' ? '/sigarh/login' : panel === 'app' ? '/app/login' : '/login')
        }
      }
      throw error
    }
  }

  return { api }
}
