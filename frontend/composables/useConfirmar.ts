// Diálogos propios de la aplicación (reemplazan confirm()/prompt() nativos del
// navegador, que muestran "<dominio> dice" y no respetan el diseño).
// Uso:
//   if (!await confirmar('¿Eliminar este registro?')) return
//   const motivo = await pedirTexto('Motivo de anulación:')   // string | null (null = canceló)
// Los pinta <AppConfirmDialog />, montado una vez en app.vue.

export interface OpcionesConfirmar {
  titulo?: string
  aceptar?: string
  cancelar?: string
  peligro?: boolean
}

export interface OpcionesTexto extends OpcionesConfirmar {
  placeholder?: string
  valor?: string
  tipo?: 'text' | 'number'
  multilinea?: boolean
}

interface EstadoDialogo {
  abierto: boolean
  modo: 'confirmar' | 'texto'
  mensaje: string
  titulo: string
  aceptar: string
  cancelar: string
  peligro: boolean
  placeholder: string
  valor: string
  tipo: 'text' | 'number'
  multilinea: boolean
}

// Acciones destructivas: botón rojo y título acorde, sin tener que indicarlo en cada llamada.
const DESTRUCTIVO = /^\s*¿?\s*(eliminar|quitar|desactivar|anular|borrar|cerrar el caso)/i

let resolver: ((valor: any) => void) | null = null

export const useConfirmar = () => {
  const estado = useState<EstadoDialogo>('app-confirmar', () => ({
    abierto: false, modo: 'confirmar', mensaje: '', titulo: '', aceptar: 'Aceptar', cancelar: 'Cancelar',
    peligro: false, placeholder: '', valor: '', tipo: 'text', multilinea: false,
  }))

  const abrir = (modo: EstadoDialogo['modo'], mensaje: string, opciones: OpcionesTexto, cancelado: any) => {
    // Si había otro diálogo abierto, se da por cancelado antes de abrir el nuevo.
    resolver?.(cancelado)
    // Varias pantallas antiguas escriben "Eliminar X?" sin el signo de apertura.
    const texto = mensaje.trim()
    mensaje = texto.endsWith('?') && !texto.includes('¿') ? '¿' + texto : texto
    const peligro = opciones.peligro ?? (modo === 'confirmar' && DESTRUCTIVO.test(mensaje))
    estado.value = {
      abierto: true, modo, mensaje, peligro,
      titulo: opciones.titulo ?? (modo === 'texto' ? 'Ingrese la información' : peligro ? 'Confirmar eliminación' : 'Confirmar acción'),
      aceptar: opciones.aceptar ?? (peligro ? 'Sí, continuar' : 'Aceptar'),
      cancelar: opciones.cancelar ?? 'Cancelar',
      placeholder: opciones.placeholder ?? '', valor: opciones.valor ?? '',
      tipo: opciones.tipo ?? 'text', multilinea: opciones.multilinea ?? false,
    }
    return new Promise((resolve) => { resolver = resolve })
  }

  const confirmar = (mensaje: string, opciones: OpcionesConfirmar = {}) =>
    abrir('confirmar', mensaje, opciones, false) as Promise<boolean>

  const pedirTexto = (mensaje: string, opciones: OpcionesTexto = {}) =>
    abrir('texto', mensaje, opciones, null) as Promise<string | null>

  const responder = (aceptado: boolean) => {
    const { modo, valor } = estado.value
    estado.value = { ...estado.value, abierto: false }
    resolver?.(modo === 'texto' ? (aceptado ? valor : null) : aceptado)
    resolver = null
  }

  return { estado, confirmar, pedirTexto, responder }
}
