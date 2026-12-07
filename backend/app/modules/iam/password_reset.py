"""Recuperación de contraseña con códigos de un solo uso enviados por Brevo HTTPS."""
import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import select, delete, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core import audit
from app.modules.iam.sessions import revoke_user_sessions
from app.core.config import settings
from app.core.database import get_db
from app.core.security import get_password_hash
import logging

from app.integrations.email_service import EmailService
from app.integrations.transactional_notifications import send_vincula_email
from app.modules.iam.activation import PENDING
from app.models.iam import Usuario, PasswordResetCode
from app.core.password_policy import StrongPassword

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/recuperar-contrasena", tags=["IAM - Recuperación"])
CODE_MINUTES = 15  # RF-029: vigencia del código
GENERIC_MESSAGE = "Si el correo está registrado, recibirás un código para restablecer tu contraseña."


class RequestCode(BaseModel):
    correo: EmailStr


class ResetPassword(BaseModel):
    correo: EmailStr
    codigo: str = Field(pattern=r"^\d{6}$")
    nueva_contrasena: StrongPassword


def _email_configured() -> bool:
    return bool(settings.BREVO_API_KEY or (settings.SMTP_USER and settings.SMTP_PASSWORD))


async def _deliver_code(recipient: str, code: str) -> bool:
    """Brevo (HTTPS) en producción; SMTP solo cuando no hay Brevo configurado (desarrollo local)."""
    if settings.BREVO_API_KEY:
        return await send_vincula_email("recuperacion_contrasena", recipient, codigo=code, minutos_validez=CODE_MINUTES)
    body = (f"Tu código de recuperación de Víncula es: {code}\n\n"
            f"Vence en {CODE_MINUTES} minutos. Si no solicitaste este cambio, ignora este mensaje. "
            "No compartas este código con nadie.")
    result = await EmailService.send_email(recipient, "Código para restablecer tu contraseña de Víncula",
                                           f"<p>{body.replace(chr(10), '<br>')}</p>", body)
    return result.get("success", False)


def code_digest(user_id, code):
    return hmac.new(settings.JWT_SECRET_KEY.encode(), f"{user_id}:{code}".encode(), hashlib.sha256).hexdigest()


@router.post("/solicitar")
async def request_code(payload: RequestCode, db: AsyncSession = Depends(get_db)):
    email = str(payload.correo).strip().lower()
    # Antes de buscar al usuario: así la respuesta no revela si el correo existe.
    if not _email_configured():
        raise HTTPException(503, "El servicio de recuperación por correo no está configurado.")
    user = (await db.execute(select(Usuario).where(func.lower(Usuario.correo_electronico) == email))).scalar_one_or_none()
    if not user or user.estado not in ("activo", PENDING):
        return {"mensaje": GENERIC_MESSAGE}
    now = datetime.now(timezone.utc)
    record = (await db.execute(select(PasswordResetCode).where(PasswordResetCode.id_usuario == user.id).with_for_update())).scalar_one_or_none()
    if record and record.solicitado_en > now - timedelta(seconds=60):
        return {"mensaje": GENERIC_MESSAGE}
    code = f"{secrets.randbelow(1000000):06d}"
    if record:
        record.codigo_hash = code_digest(user.id, code)
        record.expira_en = now + timedelta(minutes=CODE_MINUTES)
        record.solicitado_en = now
        record.intentos = 0
    else:
        record = PasswordResetCode(id_usuario=user.id, codigo_hash=code_digest(user.id, code),
                                   expira_en=now + timedelta(minutes=CODE_MINUTES), solicitado_en=now, intentos=0)
        db.add(record)
    # El proveedor debe confirmar la recepción antes de comprometer el código.
    if not await _deliver_code(user.correo_electronico, code):
        await db.rollback()
        raise HTTPException(503, "No fue posible enviar el correo. Intenta de nuevo más tarde.")
    await db.commit()
    return {"mensaje": GENERIC_MESSAGE}


@router.post("/confirmar")
async def confirm_reset(payload: ResetPassword, db: AsyncSession = Depends(get_db)):
    email = str(payload.correo).strip().lower()
    # Nunca revelar si el correo existe al validar un código.
    invalid = HTTPException(400, "Código inválido o vencido. Solicita uno nuevo.")
    user = (await db.execute(select(Usuario).where(func.lower(Usuario.correo_electronico) == email))).scalar_one_or_none()
    if not user or user.estado not in ("activo", PENDING):
        raise invalid
    record = (await db.execute(select(PasswordResetCode).where(PasswordResetCode.id_usuario == user.id).with_for_update())).scalar_one_or_none()
    now = datetime.now(timezone.utc)
    if not record or record.expira_en <= now or record.intentos >= 5:
        raise invalid
    if not hmac.compare_digest(record.codigo_hash, code_digest(user.id, payload.codigo)):
        record.intentos += 1
        await db.commit()
        raise invalid
    user.contrasena_hash = get_password_hash(payload.nueva_contrasena)
    if user.estado == PENDING:  # el código llegó a su correo: queda verificado y con la contraseña del titular
        user.estado = "activo"
    await db.delete(record)
    await revoke_user_sessions(db, user.id)
    await audit.record(db, "contrasena_restablecida", user.id)
    await db.commit()
    # Aviso de seguridad al titular: si no fue él, se entera. No bloquea el cambio si falla.
    try:
        await send_vincula_email("contrasena_actualizada", user.correo_electronico)
    except Exception as exc:  # noqa: BLE001
        logger.warning("Aviso de cambio de contraseña no enviado: tipo=%s", type(exc).__name__)
    return {"mensaje": "Contraseña actualizada. Ya puedes iniciar sesión."}
