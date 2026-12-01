"""Logo y portada de la empresa por enlace: guardados como data URI pesan cientos de KB
y viajaban repetidos dentro de cada vacante de los listados."""
import base64
import os
import re
import zlib
from typing import Optional, Tuple

_DATA_URI = re.compile(r"data:(image/(?:png|jpeg|webp));base64,(.+)", re.S)


def public_image_url(company_id, value: Optional[str], kind: str) -> Optional[str]:
    """Una URL https se deja igual; un data URI se cambia por el enlace público versionado."""
    if not value or not value.startswith("data:") or not company_id:
        return value
    base = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")  # Render la define; en local queda relativa
    return f"{base}/api/v1/empresas/imagen/{company_id}/{kind}?v={zlib.crc32(value.encode()):x}"


def decode_image(value: Optional[str]) -> Optional[Tuple[bytes, str]]:
    match = _DATA_URI.fullmatch(value or "")
    return (base64.b64decode(match.group(2)), match.group(1)) if match else None
