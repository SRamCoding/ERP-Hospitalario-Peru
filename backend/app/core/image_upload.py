"""Normalizacion generica de imagenes subidas como base64 (logos, firmas,
etc.); sin URLs remotas ni SVG. Extraido de
app/tenants/hospitales/branding.py::normalizar_logo para que otros campos con
la misma necesidad (ej. Empleado.firma_imagen_url) no reimplementen la
validacion Pillow."""
import base64
import binascii
from io import BytesIO
from PIL import Image, ImageOps, UnidentifiedImageError

FORMATOS = {"data:image/png;base64": "PNG", "data:image/jpeg;base64": "JPEG", "data:image/webp;base64": "WEBP"}


def normalizar_imagen(value: str | None, *, max_bytes: int, max_dim: tuple[int, int],
                       campo_label: str = "la imagen", limite_legible: str = "2 MB") -> str | None:
    """`campo_label` va en minuscula, con articulo, en posicion intermedia de
    frase (ej. "el logo", "tu firma")."""
    if not value:
        return None
    if len(value) > max_bytes * 4 // 3 + 128:
        raise ValueError(f"{campo_label.capitalize()} no puede superar {limite_legible}")
    prefix, sep, payload = value.partition(",")
    if not sep or prefix not in FORMATOS:
        raise ValueError(f"Selecciona {campo_label} en formato PNG, JPG o WebP")
    try:
        raw = base64.b64decode(payload, validate=True)
        if len(raw) > max_bytes:
            raise ValueError(f"{campo_label.capitalize()} no puede superar {limite_legible}")
        with Image.open(BytesIO(raw)) as source:
            if source.format != FORMATOS[prefix] or source.width * source.height > 16_000_000:
                raise ValueError(f"Formato o dimensiones no válidos ({campo_label})")
            source.load()
            img = ImageOps.exif_transpose(source).convert("RGBA")
            img.thumbnail(max_dim, Image.Resampling.LANCZOS)
            output = BytesIO()
            img.save(output, format="PNG", optimize=True)
            return "data:image/png;base64," + base64.b64encode(output.getvalue()).decode("ascii")
    except (UnidentifiedImageError, OSError, binascii.Error, Image.DecompressionBombError) as exc:
        raise ValueError("El archivo no es una imagen válida") from exc
