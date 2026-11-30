"""Quién puede consultar la afinidad de un egresado (RF-023): rol y además pertenencia."""

import uuid

from fastapi import HTTPException
from sqlalchemy import text

_COMPANY = """SELECT 1 FROM reclutadores_empresa r JOIN empresas e ON e.id = r.id_empresa
    JOIN vacantes v ON v.id_empresa = e.id JOIN postulaciones p ON p.id_vacante = v.id
    WHERE r.id_usuario = :u AND e.estado = 'aprobado' AND p.id_egresado = :g
      AND (CAST(:vac AS uuid) IS NULL OR EXISTS (SELECT 1 FROM vacantes x WHERE x.id = CAST(:vac AS uuid)
                                                  AND x.id_empresa = e.id))
    LIMIT 1"""
_IES = """SELECT 1 FROM asesores_ies a JOIN instituciones i ON i.id = a.id_institucion
    JOIN academicos_egresado ac ON ac.id_institucion = i.id
    WHERE a.id_usuario = :u AND i.estado = 'aprobado' AND ac.id_egresado = :g LIMIT 1"""


async def ensure_can_view_graduate(db, claims: dict, graduate, vacancy_id=None) -> None:
    role = claims.get("rol")
    if role == "superadmin_vincula":
        return
    if role == "egresado" and str(graduate.id_usuario) == str(claims.get("sub")):
        return
    query = _COMPANY if role in ("admin_empresa", "reclutador_empresa") else _IES if role in ("admin_ies", "asesor_ies") else None
    if query is not None:
        params = {"u": uuid.UUID(str(claims.get("sub"))), "g": graduate.id}
        if query is _COMPANY:
            params["vac"] = vacancy_id
        if (await db.execute(text(query), params)).first():
            return
    raise HTTPException(403, {"codigo": "ACCESO_DENEGADO", "mensaje": "No tienes permiso para consultar ese egresado."})
