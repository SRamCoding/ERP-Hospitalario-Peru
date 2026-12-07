"""Logo institucional para reportes PDF hospitalarios.

Tenant.logo_url ya llega normalizado a PNG en base64 por
app/tenants/hospitales/branding.py::normalizar_logo (acepta PNG/JPG/WebP en
la carga, siempre re-codifica a "data:image/png;base64,..."), así que este
helper solo necesita reconocer ese único prefijo -- no hay que soportar
otros formatos ni URLs remotas.

Mismo patrón que ya usa app/hospital/archivo_clinico/pdf.py para la Historia
Clínica; se extrae acá para no repetirlo en cada módulo con reportes PDF
(Caja, Farmacia, Laboratorio, ...).
"""
import base64
from io import BytesIO

from reportlab.platypus import Image, Spacer


def logo_flowables(logo_url: str | None, max_width: float = 140, max_height: float = 48, spacer_after: float = 6):
    """Devuelve una lista de flowables reportlab (imagen + espaciador) con el
    logo institucional, o [] si no hay logo válido -- para poder hacer
    `story.extend(logo_flowables(...))` sin condicionales en cada llamador."""
    if not logo_url or not logo_url.startswith("data:image/png;base64,"):
        return []
    try:
        image = Image(BytesIO(base64.b64decode(logo_url.split(",", 1)[1], validate=True)))
        scale = min(max_width / image.imageWidth, max_height / image.imageHeight)
        image.drawWidth = image.imageWidth * scale
        image.drawHeight = image.imageHeight * scale
        image.hAlign = "CENTER"
        return [image, Spacer(1, spacer_after)]
    except (ValueError, OSError):
        return []
