/** Same UI contract for synchronous deployment and opt-in Celery reports. */
export async function loadMonthlyReport(
  api: <T = any>(path: string, options?: any) => Promise<T>,
  query: string,
  isCurrent: () => boolean,
  delay = (ms: number) => new Promise(resolve => setTimeout(resolve, ms)),
): Promise<any | null> {
  const capabilities = await api<{ monthly_async: boolean }>('/admin/reportes/capacidades')
  if (!isCurrent()) return null
  if (!capabilities.monthly_async) {
    const report = await api(`/admin/reportes/mensuales${query}`)
    return isCurrent() ? report : null
  }
  const job = await api<{ id: string }>(`/admin/reportes/mensuales/trabajos${query}`, { method: 'POST' })
  for (let attempt = 0; attempt < 90; attempt++) {
    if (!isCurrent()) return null
    const state = await api(`/admin/reportes/mensuales/trabajos/${job.id}`)
    if (!isCurrent()) return null
    if (state.status === 'SUCCESS') return state.report
    if (state.status === 'FAILURE') throw new Error('No se pudo generar el reporte')
    await delay(2000)
  }
  throw new Error('El reporte esta tardando mas de lo esperado. Intente nuevamente en unos minutos.')
}
