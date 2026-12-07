import { readFileSync } from 'node:fs'
import { createContext, runInContext } from 'node:vm'
import assert from 'node:assert/strict'
import test from 'node:test'
import { stripTypeScriptTypes } from 'node:module'

const source = readFileSync(new URL('../composables/useApi.ts', import.meta.url), 'utf8')
function harness(client = true) {
  const auth = { user: { id: 'A', tenant_id: 'hospital', panel: 'sigarh', active_modules: ['a'] }, sessionGeneration: 0 }
  let calls = 0
  let fetcher = async () => ({ call: ++calls })
  const context = createContext({
    exports: {}, useAuthStore: () => auth,
    useRuntimeConfig: () => ({ public: { apiUrl: '/api' }, internalApiUrl: 'http://internal' }),
    $fetch: (...args) => fetcher(...args), leerCsrfToken: () => 'csrf', navigateTo: async () => {},
  })
  const code = stripTypeScriptTypes(source.replaceAll('import.meta.client', String(client))
    .replaceAll('import.meta.server', String(!client)).replaceAll('export ', ''))
    + '\nexports.useApi = useApi; exports.limpiarCacheApi = limpiarCacheApi;'
  runInContext(code, context)
  return { auth, api: context.exports.useApi().api, clear: context.exports.limpiarCacheApi,
    count: () => calls, setFetcher: f => { fetcher = f } }
}
const route = '/sigarh/mantenimiento/actividades'

test('reutiliza solo dentro de la misma identidad y hospital', async () => {
  const h = harness()
  await h.api(route); await h.api(route)
  assert.equal(h.count(), 1)
  h.auth.user.id = 'B'; await h.api(route)
  h.auth.user.panel = 'admin'; await h.api(route)
  h.auth.sessionGeneration++; await h.api(route)
  await h.api(route, { tenant: 'otro' })
  h.auth.user.active_modules = []; await h.api(route)
  assert.equal(h.count(), 6)
})
test('no comparte cache SSR ni peticiones con headers personalizados', async () => {
  for (const client of [false, true]) {
    const h = harness(client)
    const options = client ? { headers: { 'X-Tenant-ID': 'otro' } } : {}
    await h.api(route, options); await h.api(route, options)
    assert.equal(h.count(), 2)
  }
})
test('logout borra cache y descarta respuestas pendientes', async () => {
  const h = harness()
  let resolve
  h.setFetcher(() => new Promise(r => { resolve = r }))
  const pending = h.api(route)
  h.auth.sessionGeneration++; h.auth.user = null; h.clear()
  resolve({ secreto: true })
  await assert.rejects(pending, /sesion cambio/)
  h.auth.user = { id: 'A', tenant_id: 'hospital', panel: 'sigarh', active_modules: ['a'] }
  h.setFetcher(async () => ({ nuevo: true }))
  assert.equal((await h.api(route)).nuevo, true)
})
test('una escritura invalida el catalogo y GET anteriores pendientes', async () => {
  const h = harness()
  let resolve
  h.setFetcher((url, opts) => opts.method === 'PATCH' ? Promise.resolve({ ok: true }) : new Promise(r => { resolve = r }))
  const pending = h.api(route)
  await h.api(`${route}/id`, { method: 'PATCH' })
  resolve({ viejo: true }); await pending
  h.setFetcher(async () => ({ nuevo: true }))
  assert.equal((await h.api(route)).nuevo, true)
})
test('limpiar cache elimina respuestas guardadas', async () => {
  const h = harness()
  await h.api(route); h.clear(); await h.api(route)
  assert.equal(h.count(), 2)
})

test('login, MFA y logout renuevan la generacion y limpian cache', async () => {
  let clears = 0
  const context = createContext({
    exports: {}, defineStore: (_name, options) => options,
    persistedState: { sessionStorage: {} }, limpiarCacheApi: () => { clears++ },
    useRuntimeConfig: () => ({ public: { apiUrl: '/api' } }),
    leerCsrfToken: () => 'csrf', $fetch: async () => ({ user: { id: 'nuevo' } }),
  })
  const storeSource = readFileSync(new URL('../stores/auth.store.ts', import.meta.url), 'utf8')
  runInContext(stripTypeScriptTypes(storeSource.replaceAll('export ', '')) + '\nexports.store = useAuthStore;', context)
  const definition = context.exports.store
  const store = Object.assign(definition.state(), definition.actions)
  await store.login({ email: 'test', password: 'test', panel: 'sigarh' })
  assert.equal(store.sessionGeneration, 1)
  await store.mfaVerify('000000')
  assert.equal(store.sessionGeneration, 2)
  await store.logout()
  assert.equal(store.sessionGeneration, 3)
  assert.equal(store.user, null)
  assert.equal(clears, 3)
})
