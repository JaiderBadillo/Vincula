"""
RF-001: la cuenta de egresado nace «pendiente de activación» y se activa con un enlace enviado a su correo.

El token va firmado con una clave propia, así nunca sirve como token de sesión. No se guarda en la base:
solo puede pasar una cuenta pendiente a activa, de modo que repetirlo no hace nada.
"""

import time
import uuid
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from jose import JWTError, jwt
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core import audit
from app.core.config import settings
from app.core.database import get_db
from app.integrations.transactional_notifications import FRONTEND_URL, send_vincula_email
from app.modules.graduates.models import Egresado
from app.modules.iam.models import Usuario

PENDING = "pendiente_verificacion"
TTL = timedelta(hours=24)
RESEND_SECONDS = 60
_last_sent: dict = {}  # shortcut: en memoria; con varios procesos, cada uno cuenta su propia espera

router = APIRouter()


class PendingActivation(Exception):
    """Credenciales correctas de una cuenta que aún no se ha activado."""

    def __init__(self, user):
        self.user = user


def _key() -> str:
    return f"{settings.JWT_SECRET_KEY}:activacion"


def activation_token(user_id) -> str:
    return jwt.encode({"sub": str(user_id), "exp": datetime.now(timezone.utc) + TTL}, _key(), algorithm=settings.JWT_ALGORITHM)


async def send_activation(db: AsyncSession, user) -> bool:
    """Envía el enlace. Devuelve False si el proveedor de correo no lo aceptó."""
    if time.monotonic() - _last_sent.get(user.id, -RESEND_SECONDS) < RESEND_SECONDS:
        return True  # ya salió hace menos de un minuto
    name = (await db.execute(select(Egresado.nombre_completo).where(Egresado.id_usuario == user.id))).scalar_one_or_none()
    sent = await send_vincula_email("registro_egresado", user.correo_electronico, nombre=name,
                                    activar_url=f"{FRONTEND_URL}/activar-cuenta#token={activation_token(user.id)}")
    if sent:
        _last_sent[user.id] = time.monotonic()
    return sent


async def pending_response(db: AsyncSession, user) -> HTTPException:
    sent = await send_activation(db, user)
    return HTTPException(403, "Tu cuenta aún no está activada. Abre el enlace que enviamos a tu correo."
                         if sent else "Tu cuenta aún no está activada y no pudimos enviar el correo. Intenta de nuevo más tarde.")


class Activation(BaseModel):
    token: str = Field(min_length=20, max_length=1000)


@router.post("/activar")
async def activate(payload: Activation, db: AsyncSession = Depends(get_db)):
    invalid = HTTPException(400, "El enlace no es válido o venció. Inicia sesión para recibir uno nuevo.")
    try:
        user_id = uuid.UUID(jwt.decode(payload.token, _key(), algorithms=[settings.JWT_ALGORITHM])["sub"])
    except (JWTError, KeyError, ValueError):
        raise invalid from None
    user = (await db.execute(select(Usuario).where(Usuario.id == user_id))).scalar_one_or_none()
    if user is None or user.estado not in ("activo", PENDING):
        raise invalid
    if user.estado == PENDING:
        user.estado = "activo"
        await audit.record(db, "cuenta_activada", user.id)
        await db.commit()
    return {"mensaje": "Tu cuenta está activa. Ya puedes iniciar sesión."}
