// Paginación en el navegador sobre una lista ya filtrada (para catálogos cuyo
// endpoint devuelve la lista completa y lo consumen también otras pantallas).
// Uso:  const pag = usePaginacion(filteredItems)  →  v-for="item in pag.visibles.value"
export const usePaginacion = <T>(lista: Ref<T[]> | ComputedRef<T[]>, tamanoInicial = 10) => {
  const page = ref(1)
  const pageSize = ref(tamanoInicial)
  const total = computed(() => lista.value.length)
  const pages = computed(() => Math.max(1, Math.ceil(total.value / pageSize.value)))
  const visibles = computed(() => lista.value.slice((page.value - 1) * pageSize.value, page.value * pageSize.value))
  const desde = computed(() => (total.value ? (page.value - 1) * pageSize.value + 1 : 0))
  const hasta = computed(() => Math.min(page.value * pageSize.value, total.value))
  const irA = (p: number) => { page.value = Math.min(Math.max(1, p), pages.value) }

  // Un filtro nuevo o un cambio de tamaño vuelve a la primera página; si se
  // eliminan filas y la página queda vacía, retrocede a la última válida.
  watch(pageSize, () => { page.value = 1 })
  watch(total, (n, antes) => { if (n !== antes) page.value = Math.min(page.value, pages.value) })

  return { page, pageSize, total, pages, visibles, desde, hasta, irA }
}
