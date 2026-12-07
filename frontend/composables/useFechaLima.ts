// `new Date().toISOString().split('T')[0]` da la fecha en UTC, no en hora de
// Lima (UTC-5): entre las 19:00 y medianoche, "hoy" ya cambió de dia en UTC
// pero todavia no en Peru -- formularios que usaban ese patron como valor
// por defecto mostraban la fecha de mañana durante esas horas.
export const fechaLimaHoy = (): string => {
  return new Date().toLocaleDateString('en-CA', { timeZone: 'America/Lima' })
}
