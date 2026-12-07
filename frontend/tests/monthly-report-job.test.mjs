import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { stripTypeScriptTypes } from 'node:module'
import { createContext, runInContext } from 'node:vm'
import test from 'node:test'

const source = readFileSync(new URL('../utils/monthlyReportJob.ts', import.meta.url), 'utf8')
const context = createContext({ exports: {}, setTimeout })
runInContext(stripTypeScriptTypes(source.replace('export ', '')) + '\nexports.load = loadMonthlyReport', context)
const load = context.exports.load

test('deployment without worker keeps synchronous report', async () => {
  const paths = []
  const result = await load(async path => {
    paths.push(path)
    return path.endsWith('capacidades') ? { monthly_async: false } : { month: '2026-09' }
  }, '?month=2026-09', () => true)
  assert.equal(result.month, '2026-09')
  assert.equal(paths.length, 2)
})

test('async report waits for success', async () => {
  let polls = 0
  const result = await load(async (path, options) => {
    if (path.endsWith('capacidades')) return { monthly_async: true }
    if (options?.method === 'POST') return { id: 'job' }
    return ++polls === 1 ? { status: 'PENDING' } : { status: 'SUCCESS', report: { month: '2026-09' } }
  }, '?month=2026-09', () => true, async () => {})
  assert.equal(polls, 2)
  assert.equal(result.month, '2026-09')
})

test('obsolete request neither enqueues nor displays results', async () => {
  let current = true
  let calls = 0
  const result = await load(async () => { calls++; current = false; return { monthly_async: true } }, '', () => current)
  assert.equal(result, null)
  assert.equal(calls, 1)
})

test('failed worker yields a visible error', async () => {
  await assert.rejects(load(async (path, options) => {
    if (path.endsWith('capacidades')) return { monthly_async: true }
    return options?.method === 'POST' ? { id: 'job' } : { status: 'FAILURE' }
  }, '', () => true), /No se pudo/)
})

test('polling has a finite timeout', async () => {
  let polls = 0
  await assert.rejects(load(async (path, options) => {
    if (path.endsWith('capacidades')) return { monthly_async: true }
    if (options?.method === 'POST') return { id: 'job' }
    polls++; return { status: 'PENDING' }
  }, '', () => true, async () => {}), /tardando/)
  assert.equal(polls, 90)
})
