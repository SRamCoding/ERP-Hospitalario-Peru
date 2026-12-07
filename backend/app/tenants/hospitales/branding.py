"""Logos institucionales normalizados; sin URLs remotas ni SVG."""
from app.core.image_upload import normalizar_imagen

MAX_LOGO_BYTES = 2 * 1024 * 1024


def normalizar_logo(value: str | None) -> str | None:
    return normalizar_imagen(value, max_bytes=MAX_LOGO_BYTES, max_dim=(768, 768),
                              campo_label="el logo", limite_legible="2 MB")
