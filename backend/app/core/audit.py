"""
Registro de auditoría (RNF-006): quién, desde qué IP, qué evento y cuándo (ISO 8601 UTC).

Cada evento se inserta en `registro_auditoria` (solo inserción: ver la migración) y se emite como una línea
JSON en el log de la aplicación. Nunca guarda nombres, correos, contraseñas, tokens ni datos bancarios.
"""

import json
import logging
import re
from contextvars import ContextVar
from datetime import datetime, timezone

from sqlalchemy import event, inspect, text
from sqlalchemy.orm import Session

logger = logging.getLogger("vincula.auditoria")

client_ip: ContextVar = ContextVar("client_ip", default=None)
actor: ContextVar = ContextVar("actor", default=None)  # claims del usuario autenticado

_SECRET_KEY = re.compile(r"pass|contrase|clave|token|secret|credential|authorization|cookie|tarjeta|cvv|iban|banc|cuenta_numero|hash", re.I)
_SECRET_VALUE = re.compile(r"eyJ[\w-]{10,}\.[\w-]+\.[\w-]+|\b(?:\d[ -]?){13,19}\b|\$2[aby]\$\d\d\$")

# Cambios de estado que se auditan solos: tabla -> columna
_TRACKED = {"usuarios": "estado", "empresas": "estado", "instituciones": "estado", "vacantes": "estado",
            "postulaciones": "fase_actual", "reclutadores_empresa": "estado", "asesores_ies": "estado",
            "academicos_egresado": "estado_verificacion"}

_INSERT = text("""INSERT INTO registro_auditoria (ocurrido_en, evento, id_usuario, ip_origen, registro)
                  VALUES (:fecha, :evento, :usuario, :ip, CAST(:registro AS jsonb))""")


def sanitize(value):
    """Quita claves sensibles y enmascara valores con forma de token, tarjeta o hash."""
    if isinstance(value, dict):
        return {k: sanitize(v) for k, v in value.items() if not _SECRET_KEY.search(str(k))}
    if isinstance(value, (list, tuple)):
        return [sanitize(v) for v in value]
    if isinstance(value, str):
        return _SECRET_VALUE.sub("[omitido]", value)[:300]
    return value if value is None or isinstance(value, (bool, int, float)) else sanitize(str(value))


def build_entry(evento: str, id_usuario=None, **detalle) -> dict:
    claims = actor.get() or {}
    user = id_usuario or claims.get("sub")
    now = datetime.now(timezone.utc)
    record = {"fecha": now.isoformat().replace("+00:00", "Z"), "evento": evento,
              "usuario": str(user) if user else None, "ip": client_ip.get(), **sanitize(detalle)}
    return {"fecha": now, "evento": evento, "usuario": str(user) if user else None, "ip": client_ip.get(),
            "registro": json.dumps(record, ensure_ascii=False)}


def _write(connection, entry: dict) -> None:
    logger.info(entry["registro"])
    # Savepoint: sin la migración aplicada, o ante un fallo, la operación del usuario no se pierde.
    try:
        with connection.begin_nested():
            connection.execute(_INSERT, entry)
    except Exception as exc:  # noqa: BLE001
        logger.error("Auditoría no persistida: evento=%s tipo=%s", entry["evento"], type(exc).__name__)


async def record(db, evento: str, id_usuario=None, **detalle) -> None:
    """Registra un evento en la misma transacción de la sesión (lo confirma el commit de quien llama)."""
    entry = build_entry(evento, id_usuario, **detalle)
    try:
        connection = await db.connection()
        await connection.run_sync(_write, entry)
    except Exception as exc:  # noqa: BLE001  (la auditoría nunca tumba la operación)
        logger.error("Auditoría no persistida: evento=%s tipo=%s", evento, type(exc).__name__)


@event.listens_for(Session, "after_flush")
def _record_state_changes(session, _context):
    changes = []
    for obj in list(session.new) + list(session.dirty) + list(session.deleted):
        table = getattr(obj, "__tablename__", None)
        column = _TRACKED.get(table)
        if not column:
            continue
        history = inspect(obj).attrs[column].history
        if obj in session.deleted:
            before, after = getattr(obj, column, None), "eliminado"
        elif obj in session.new or not history.has_changes():
            continue
        else:
            before = history.deleted[0] if history.deleted else None
            after = history.added[0] if history.added else None
            if before == after:
                continue
        changes.append(build_entry("cambio_estado", entidad=table, id_entidad=str(getattr(obj, "id", "")),
                                   anterior=str(before) if before is not None else None, nuevo=str(after)))
    if changes:
        connection = session.connection()
        for entry in changes:
            _write(connection, entry)
