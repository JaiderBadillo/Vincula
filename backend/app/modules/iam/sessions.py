"""
Sesión renovable (RF-002, RF-036, RNF-004): token de refresco opaco, rotativo y de un solo uso,
entregado únicamente en una cookie HttpOnly, Secure y SameSite=Strict. En la base solo queda su SHA-256.
"""

import hashlib
import logging
import secrets
import uuid
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core import audit, dependencies
from app.core.config import settings
from app.core.database import get_db
from app.modules.iam.models import Usuario
from app.modules.iam.services import IAMService

logger = logging.getLogger(__name__)
router = APIRouter(tags=["IAM - Sesión"])

COOKIE = "vincula_rt"
COOKIE_PATH = "/api/v1/auth"


def _hash(raw: str) -> str:
    return hashlib.sha256(raw.encode()).hexdigest()


def _cookie_flags() -> dict:
    return {"path": COOKIE_PATH, "httponly": True, "secure": True, "samesite": settings.REFRESH_COOKIE_SAMESITE}


def set_cookie(response: Response, raw: str) -> None:
    response.set_cookie(COOKIE, raw, max_age=settings.REFRESH_TOKEN_DAYS * 86400, **_cookie_flags())


async def _insert(db, user_id, family) -> str:
    raw = secrets.token_urlsafe(48)
    await db.execute(text("""INSERT INTO sesiones_refresco (id_usuario, familia, token_hash, expira_en)
                             VALUES (:u, :f, :h, :e)"""),
                     {"u": user_id, "f": family, "h": _hash(raw),
                      "e": datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_DAYS)})
    return raw


async def start_session(db: AsyncSession, response: Response, user_id: str):
    """Abre una familia de refresco. Devuelve el `sid` del token de acceso, o None sin la migración aplicada."""
    family = uuid.uuid4()
    try:
        raw = await _insert(db, uuid.UUID(str(user_id)), family)
        await db.commit()
    except Exception as exc:  # noqa: BLE001
        await db.rollback()
        logger.error("Sin sesión renovable: tipo=%s (¿falta aplicar la migración?)", type(exc).__name__)
        return None
    set_cookie(response, raw)
    return str(family)


async def revoke_user_sessions(db: AsyncSession, user_id, except_family=None) -> None:
    """Cierra todas las sesiones renovables de una cuenta (supresión, cambio de contraseña, suspensión)."""
    try:
        async with db.begin_nested():
            rows = (await db.execute(text("""UPDATE sesiones_refresco SET revocado_en = now()
                WHERE id_usuario = :u AND revocado_en IS NULL
                  AND (CAST(:f AS uuid) IS NULL OR familia <> CAST(:f AS uuid))
                RETURNING familia"""), {"u": user_id, "f": except_family})).scalars().all()
    except Exception as exc:  # noqa: BLE001
        logger.error("No se revocaron sesiones: tipo=%s", type(exc).__name__)
        return
    dependencies.REVOKED_SESSIONS.update(str(f) for f in rows)


async def _revoke_family(db, family) -> None:
    await db.execute(text("UPDATE sesiones_refresco SET revocado_en = now() WHERE familia = :f AND revocado_en IS NULL"),
                     {"f": family})
    dependencies.REVOKED_SESSIONS.add(str(family))


def _rejected(message="Tu sesión terminó. Inicia sesión de nuevo.") -> HTTPException:
    return HTTPException(401, message)


@router.post("/refresh")
async def refresh(request: Request, response: Response, db: AsyncSession = Depends(get_db)):
    raw = request.cookies.get(COOKIE)
    if not raw:
        raise _rejected()
    row = (await db.execute(text("""SELECT id, id_usuario, familia, usado_en, revocado_en, expira_en
                                    FROM sesiones_refresco WHERE token_hash = :h FOR UPDATE"""),
                            {"h": _hash(raw)})).first()
    if not row or row.revocado_en or row.expira_en <= datetime.now(timezone.utc):
        raise _rejected()
    if row.usado_en:
        # Alguien presentó un token ya rotado: puede ser una copia robada, se cierra toda la familia.
        await _revoke_family(db, row.familia)
        await audit.record(db, "refresco_reutilizado", row.id_usuario)
        await db.commit()  # antes de lanzar: get_db haría rollback
        raise _rejected()

    user = (await db.execute(select(Usuario).where(Usuario.id == row.id_usuario))).scalar_one_or_none()
    if not user or user.estado != "activo" or str(user.id) in dependencies.SUSPENDED_USERS:
        await _revoke_family(db, row.familia)
        await db.commit()
        raise _rejected()

    await db.execute(text("UPDATE sesiones_refresco SET usado_en = now() WHERE id = :i"), {"i": row.id})
    new_raw = await _insert(db, row.id_usuario, row.familia)
    context = await IAMService.user_context(db, user)
    context["sid"] = str(row.familia)
    await db.commit()
    set_cookie(response, new_raw)
    return IAMService.create_token_for_user(context)


@router.post("/logout")
async def logout(request: Request, response: Response, db: AsyncSession = Depends(get_db)):
    raw = request.cookies.get(COOKIE)
    if raw:
        row = (await db.execute(text("SELECT id_usuario, familia FROM sesiones_refresco WHERE token_hash = :h"),
                                {"h": _hash(raw)})).first()
        if row:
            await _revoke_family(db, row.familia)
            await audit.record(db, "cierre_sesion", row.id_usuario)
            await db.commit()
    response.delete_cookie(COOKIE, **_cookie_flags())
    return {"mensaje": "Sesión cerrada."}
