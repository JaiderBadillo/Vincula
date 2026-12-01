"""
Mis entrevistas: calendario del egresado y del equipo de la empresa, con el enlace de la reunión y una nota
compartida (por ejemplo, el enlace de Zoom o Teams cuando la reunión no la creó Vincula).
"""

import uuid
from datetime import date, datetime, timezone
from typing import Any, Dict, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import require_role
from app.integrations.meetings import JITSI_BASE

router = APIRouter(prefix="/entrevistas", tags=["ATS - Mis entrevistas"])
ROLES = ["egresado", "admin_empresa", "reclutador_empresa"]

_BASE = """
    SELECT t.id, t.fecha_entrevista, t.franja_horaria, t.modalidad, t.url_reunion, t.objetivo, t.estado::text AS estado,
           t.nota, t.nota_autor, t.nota_actualizada_en, v.titulo AS vacante, v.codigo_vacante,
           COALESCE(e.nombre_comercial, e.razon_social) AS empresa, g.nombre_completo AS candidato, r.nombre_completo AS reclutador
    FROM entrevistas_postulacion t
    JOIN postulaciones p ON p.id = t.id_postulacion
    JOIN vacantes v ON v.id = p.id_vacante
    JOIN empresas e ON e.id = v.id_empresa
    JOIN egresados g ON g.id = p.id_egresado
    LEFT JOIN reclutadores_empresa r ON r.id = t.id_reclutador
"""


def _scope(user: Dict[str, Any]):
    """Condición SQL y parámetros: cada quien ve solo sus entrevistas. El texto es fijo, nunca viene del usuario."""
    uid = uuid.UUID(str(user["sub"]))
    if user["rol"] == "egresado":
        return "g.id_usuario = :u", {"u": uid}
    try:
        company = uuid.UUID(str(user.get("id_entidad")))
    except ValueError:
        raise HTTPException(status_code=400, detail="Tu cuenta no está vinculada a una empresa.") from None
    if user["rol"] == "admin_empresa":
        return "v.id_empresa = :c", {"c": company}
    # El reclutador ve las que programó y las de las vacantes a su cargo.
    return ("v.id_empresa = :c AND EXISTS (SELECT 1 FROM reclutadores_empresa me WHERE me.id_usuario = :u "
            "AND (me.id = t.id_reclutador OR me.id = v.id_reclutador_responsable))"), {"c": company, "u": uid}


def _item(r, rol: str) -> Dict[str, Any]:
    link = r["url_reunion"] if r["modalidad"] == "Virtual" else None
    return {
        "id": str(r["id"]), "fecha": r["fecha_entrevista"].isoformat(), "franja": r["franja_horaria"],
        "modalidad": r["modalidad"], "objetivo": r["objetivo"], "estado": r["estado"],
        "enlace": link, "enlace_vincula": bool(link and link.startswith(f"{JITSI_BASE}/Vincula-")),
        "lugar": r["url_reunion"] if r["modalidad"] != "Virtual" else None,
        "vacante": r["vacante"], "codigo_vacante": r["codigo_vacante"], "empresa": r["empresa"],
        "candidato": r["candidato"] if rol != "egresado" else None, "reclutador": r["reclutador"],
        "nota": r["nota"], "nota_autor": r["nota_autor"],
        "nota_actualizada_en": r["nota_actualizada_en"].isoformat() if r["nota_actualizada_en"] else None,
    }


@router.get("/mias")
async def my_interviews(desde: date = Query(...), hasta: date = Query(...),
                        user: Dict[str, Any] = Depends(require_role(ROLES)), db: AsyncSession = Depends(get_db)):
    if (hasta - desde).days > 100 or hasta < desde:
        raise HTTPException(status_code=422, detail="Consulta como máximo 100 días.")
    where, params = _scope(user)
    rows = (await db.execute(text(f"{_BASE} WHERE {where} AND t.fecha_entrevista BETWEEN :d AND :h "
                                  "ORDER BY t.fecha_entrevista, t.franja_horaria"), {**params, "d": desde, "h": hasta})).mappings().all()
    return [_item(r, user["rol"]) for r in rows]


class NoteRequest(BaseModel):
    nota: Optional[str] = Field(None, max_length=1000)


@router.put("/{interview_id}/nota")
async def save_note(interview_id: uuid.UUID, payload: NoteRequest,
                    user: Dict[str, Any] = Depends(require_role(ROLES)), db: AsyncSession = Depends(get_db)):
    """Nota compartida de la entrevista: la ven el egresado y la empresa. Vacía, se borra."""
    where, params = _scope(user)
    row = (await db.execute(text(f"{_BASE} WHERE {where} AND t.id = :i"), {**params, "i": interview_id})).mappings().first()
    if row is None:
        raise HTTPException(status_code=404, detail="Entrevista no encontrada.")
    nota = (payload.nota or "").strip() or None
    autor = "egresado" if user["rol"] == "egresado" else "empresa"
    await db.execute(text("""UPDATE entrevistas_postulacion SET nota = :n, nota_autor = :a, nota_actualizada_en = :t WHERE id = :i"""),
                     {"n": nota, "a": autor if nota else None, "t": datetime.now(timezone.utc) if nota else None, "i": interview_id})
    await db.commit()
    row = (await db.execute(text(f"{_BASE} WHERE t.id = :i"), {"i": interview_id})).mappings().first()
    return _item(row, user["rol"])
