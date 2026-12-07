"""Helpers de zona horaria para fechas/horas de NEGOCIO (no timestamps de
auditoría, que deben seguir en UTC vía datetime.utcnow()).

Antes varios puntos de sigarh/movimientos usaban date.today()/datetime.now()
"a secas", que toman la hora del SERVIDOR -- en un contenedor Docker eso
normalmente es UTC, no America/Lima (UTC-5 todo el año, sin horario de
verano). Cerca de la medianoche en Lima (19:00-00:00 UTC) esas llamadas
calculaban un dia calendario distinto al que realmente es en el hospital:
ej. una papeleta creada a las 20:00 hora Lima (01:00 UTC del dia siguiente)
se registraba con fecha_tramite del dia siguiente en vez de "hoy" en Lima.

Ya existe el mismo concepto en el frontend (composables/useFechaLima.ts,
fechaLimaHoy()) para los DEFAULTS de formularios; esto es el equivalente
para el backend, usando zoneinfo (stdlib, sin dependencia nueva).
"""
from datetime import date, datetime
from zoneinfo import ZoneInfo

TZ_LIMA = ZoneInfo("America/Lima")


def ahora_lima() -> datetime:
    """Instante actual con tzinfo=America/Lima (aware, no naive)."""
    return datetime.now(TZ_LIMA)


def hoy_lima() -> date:
    """Fecha calendario de HOY en America/Lima."""
    return ahora_lima().date()


def hora_lima_hhmm() -> str:
    """Hora actual en America/Lima como "HH:MM" (mismo formato que ya usan
    Papeleta.hora_salida/hora_retorno)."""
    return ahora_lima().strftime("%H:%M")
