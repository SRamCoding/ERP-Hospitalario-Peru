import { readFileSync } from 'node:fs'
import { createContext, runInContext } from 'node:vm'
import { stripTypeScriptTypes } from 'node:module'
import assert from 'node:assert/strict'
import test from 'node:test'
import { ref, computed, watch } from 'vue'

function harness(page, names) {
  const source = readFileSync(new URL(`../pages/sigarh/${page}/index.vue`, import.meta.url), 'utf8')
    .match(/<script setup lang="ts">([\s\S]*?)<\/script>/)[1]
  let fetcher = async () => ({ items: [], total: 0 })
  let dispose
  const context = createContext({ ref, computed, watch, URLSearchParams,
    definePageMeta() {}, useRoute: () => ({ query: { tenant: 'test' } }),
    useApi: () => ({ api: (...args) => fetcher(...args) }),
    onMounted() {}, onBeforeUnmount: f => { dispose = f },
    setTimeout: () => 1, clearTimeout() {}, apiErr: e => e.message,
  })
  runInContext(stripTypeScriptTypes(source) + `\nglobalThis.state = {${names}}`, context)
  return { ...context.state, setFetcher: f => { fetcher = f }, dispose: () => dispose?.() }
}
const deferred = () => { let resolve, reject; const promise = new Promise((a, b) => { resolve = a; reject = b }); return { promise, resolve, reject } }
const result = name => ({ items: [{ nombre: name }], total: 2 })

for (const module of ['laboratorio', 'imagenologia']) {
  const setup = () => harness(`${module}/examenes`, 'cargar,cargarMas,busqueda,error,lista,loading,loadingMas')
  test(`${module}: recupera una consulta fallida`, async () => {
    const h = setup()
    h.setFetcher(async () => { throw Error('sin red') }); await h.cargar()
    assert.equal(h.error.value, 'sin red')
    h.setFetcher(async () => result('ok')); await h.cargar()
    assert.equal(h.error.value, ''); assert.equal(h.lista.value[0].nombre, 'ok')
  })
  test(`${module}: descarta respuestas fuera de orden`, async () => {
    const h = setup(), old = deferred(), current = deferred(); let calls = 0
    h.setFetcher(() => (++calls === 1 ? old : current).promise)
    h.busqueda.value = 'antes'; const p1 = h.cargar()
    h.busqueda.value = 'ahora'; const p2 = h.cargar()
    current.resolve(result('ahora')); await p2
    old.resolve(result('antes')); await p1
    assert.equal(h.lista.value[0].nombre, 'ahora'); assert.equal(h.loading.value, false)
  })
  test(`${module}: invalida inmediatamente durante debounce y descarta errores antiguos`, async () => {
    const h = setup(), old = deferred()
    h.setFetcher(() => old.promise); const p = h.cargar()
    h.busqueda.value = 'otra'
    old.reject(Error('error viejo')); await p
    assert.equal(h.error.value, ''); assert.equal(h.loading.value, true)
    assert.equal(h.lista.value.length, 0)
  })
  test(`${module}: no duplica paginacion ni mezcla paginas de otro filtro`, async () => {
    const h = setup(); h.setFetcher(async () => result('primera')); await h.cargar()
    const old = deferred(); let calls = 0
    h.setFetcher(() => { calls++; return old.promise })
    const p1 = h.cargarMas(); await h.cargarMas(); assert.equal(calls, 1)
    h.busqueda.value = 'nuevo filtro'
    h.setFetcher(async () => result('nueva')); await h.cargar()
    old.resolve(result('pagina vieja')); await p1
    assert.equal(h.lista.value.length, 1); assert.equal(h.lista.value[0].nombre, 'nueva')
  })
  test(`${module}: desmontar invalida respuestas pendientes`, async () => {
    const h = setup(), pending = deferred(); h.setFetcher(() => pending.promise)
    const p = h.cargar(); h.dispose(); pending.resolve(result('tarde')); await p
    assert.equal(h.lista.value.length, 0)
  })
}

for (const module of ['vacaciones', 'licencias']) {
  const setup = () => harness(`movimientos/${module}`, 'cargarResumen,resumen,resumenLoading,resumenError')
  test(`${module}: diferencia error, carga y cero genuino y permite reintentar`, async () => {
    const h = setup(); assert.equal(h.resumen.value, null)
    h.setFetcher(async () => { throw Error('sin red') }); await h.cargarResumen()
    assert.equal(h.resumen.value, null); assert.equal(h.resumenError.value, 'sin red')
    h.setFetcher(async () => ({ pendiente: 0, aprobado: 0, rechazado: 0, dias_aprobados: 0 }))
    await h.cargarResumen()
    assert.equal(h.resumen.value.pendiente, 0); assert.equal(h.resumenError.value, '')
    assert.equal(h.resumenLoading.value, false)
  })
  test(`${module}: no conserva resumen anterior ni acepta respuestas obsoletas`, async () => {
    const h = setup(), old = deferred(), current = deferred(); let calls = 0
    h.setFetcher(() => (++calls === 1 ? old : current).promise)
    const p1 = h.cargarResumen(), p2 = h.cargarResumen()
    current.resolve({ pendiente: 8 }); await p2
    old.resolve({ pendiente: 99 }); await p1
    assert.equal(h.resumen.value.pendiente, 8)
    h.setFetcher(async () => { throw Error('fallo') }); await h.cargarResumen()
    assert.equal(h.resumen.value, null)
  })
}
