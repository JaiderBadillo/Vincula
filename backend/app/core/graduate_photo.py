"""
Foto del egresado para quien ya puede verlo (su IES, el reclutador de su postulación).

La foto subida vive en perfil_adicional.photo como data URI (cientos de KB): no se incrusta en las
listas. Se entrega un enlace firmado que solo recibe quien obtuvo la lista; vence en uno o dos días y
es el mismo durante el día, así el navegador lo guarda en caché.
"""

import base64
import os
import re
import zlib
from datetime import datetime, timedelta, timezone
from typing import Optional, Tuple

from jose import JWTError, jwt

from app.core.config import settings

_DATA_URI = re.compile(r"data:(image/(?:jpeg|png|webp));base64,(.+)", re.S)


def _key() -> str:
    return f"{settings.JWT_SECRET_KEY}:foto-egresado"


def photo_url(graduate) -> Optional[str]:
    """URL de la foto del egresado, o None si no subió una (las de Google solo muestran la inicial)."""
    extra = graduate.perfil_adicional if isinstance(getattr(graduate, "perfil_adicional", None), dict) else {}
    photo = extra.get("photo")
    if isinstance(photo, str) and photo.startswith("data:image/"):
        expires = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=2)
        token = jwt.encode({"sub": str(graduate.id), "v": f"{zlib.crc32(photo.encode()):x}", "exp": expires},
                           _key(), algorithm=settings.JWT_ALGORITHM)
        base = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")
        return f"{base}/api/v1/egresados/foto/{graduate.id}?t={token}"
    avatar = getattr(graduate, "url_avatar", None) or (photo if isinstance(photo, str) else None)
    if avatar and avatar.startswith("https://") and "googleusercontent.com" not in avatar:
        return avatar
    return None


def token_allows(token: str, graduate_id) -> bool:
    try:
        return jwt.decode(token, _key(), algorithms=[settings.JWT_ALGORITHM]).get("sub") == str(graduate_id)
    except JWTError:
        return False


def decode_photo(value) -> Optional[Tuple[bytes, str]]:
    match = _DATA_URI.fullmatch(value or "") if isinstance(value, str) else None
    return (base64.b64decode(match.group(2)), match.group(1)) if match else None
