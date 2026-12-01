"""Recuperación para el Copiloto de Carrera: perfil académico del egresado,
guías curadas, fragmentos del CV y vacantes reales abiertas en Víncula."""

import hashlib
import json
import math
import re
import unicodedata
from collections import Counter
from functools import lru_cache
from pathlib import Path

from sqlalchemy import text as sql

from app.core.text_similarity import TfidfIndex
from app.modules.convenios.visibility import SQL_VISIBLE_PARA_EG

STOP = frozenset("a al como con de del el en es la las lo los mi mis para por que se su sus tu un una unas unos y yo quiero puedes ayuda dame hacer sobre este esta cual cómo".split())
INTERVIEW_PATTERN = re.compile(
    r"\b(entrevista|entrevistador|entrevistas|simula\w*|practic\w*\s+(?:una\s+)?entrevista|caso\s+pr[aá]ctico)\b",
    re.IGNORECASE,
)


def is_interview_query(query: str) -> bool:
    """Indica si la consulta corresponde a una práctica o simulación de entrevista."""
    return bool(INTERVIEW_PATTERN.search(query or ""))


def tokens(value: str) -> list[str]:
    plain = unicodedata.normalize("NFKD", value.lower())
    plain = "".join(c for c in plain if not unicodedata.combining(c))
    return [t for t in re.findall(r"[a-z0-9]+", plain) if len(t) > 2 and t not in STOP]


@lru_cache(maxsize=1)
def knowledge() -> tuple[dict, ...]:
    file = Path(__file__).with_name("career_knowledge.json")
    return tuple(json.loads(file.read_text(encoding="utf-8")))


def cv_chunks(cv_text: str, size: int = 1300) -> list[dict]:
    """Corta en límites de palabra, con pequeña superposición para no perder contexto."""
    text = re.sub(r"\s+", " ", cv_text).strip()
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            boundary = text.rfind(" ", start + size // 2, end)
            if boundary > start:
                end = boundary
        body = text[start:end]
        digest = hashlib.sha256(body.encode()).hexdigest()[:12]  # el mismo texto conserva su identificador
        chunks.append({"id": f"cv_{len(chunks) + 1}", "title": f"CV adjunto · fragmento {len(chunks) + 1}", "text": body,
                       "stable_id": f"cv:{digest}", "tipo": "cv", "version": digest,
                       "procedencia": "Hoja de vida adjuntada en esta conversación",
                       "permiso": "Del propio egresado; se usa para esta consulta y no se almacena"})
        if end == len(text):
            break
        start = max(start + 1, end - 120)
    return chunks


def describe(doc: dict) -> dict:
    """Las guías toman su identificador estable de la versión del corpus."""
    if "stable_id" in doc:
        return doc
    return {**doc, "stable_id": f"guia:{doc['id']}@{doc.get('version')}", "tipo": "guia"}


def rank_vacancy_docs(
    query: str,
    docs: list[dict],
    limit: int = 2,
    min_similarity: float = 0.1,
    fallback_top: bool = False,
) -> list[dict]:
    """Las vacantes más parecidas a la consulta (TF-IDF + coseno).
    En modo entrevista (fallback_top=True), si el usuario no nombró una vacante
    específica, entrega las vacantes afines a su carrera para contextualizar la simulación."""
    if not docs:
        return []
    index = TfidfIndex([d["title"] + " " + d["text"] for d in docs])
    matched = [docs[i] for i, _ in index.best_matches(query, limit=limit, min_similarity=min_similarity)]
    if not matched and fallback_top:
        return docs[:limit]
    return matched


PERFIL_EGRESADO_SQL = """
    SELECT eg.id, eg.actualizado_en, eg.titular_profesional, eg.ciudad_residencia,
           pa.nombre AS programa, ae.nivel_formacion, ae.ano_graduacion,
           inst.nombre_oficial AS institucion,
           array_remove(array_agg(DISTINCT tc.nombre), NULL) AS competencias
    FROM egresados eg
    LEFT JOIN academicos_egresado ae ON ae.id_egresado = eg.id
    LEFT JOIN programas_academicos pa ON pa.id = ae.id_programa
    LEFT JOIN instituciones inst ON inst.id = ae.id_institucion
    LEFT JOIN competencias_egresado ce ON ce.id_egresado = eg.id
    LEFT JOIN taxonomia_competencias tc ON tc.id = ce.id_competencia
    WHERE eg.id = CAST(:eid AS uuid) OR eg.id_usuario = CAST(:uid AS uuid)
    GROUP BY eg.id, pa.nombre, ae.nivel_formacion, ae.ano_graduacion, inst.nombre_oficial
    ORDER BY ae.ano_graduacion DESC NULLS LAST
    LIMIT 1
"""


VACANTES_AFINES_SQL = """
    SELECT v.id, v.actualizado_en, v.titulo, COALESCE(e.nombre_comercial, e.razon_social) AS empresa,
           e.sector_economico, e.tamano_empresa, e.ciudad AS ciudad_empresa,
           COALESCE(NULLIF(TRIM(e.descripcion_corporativa), ''), e.descripcion_ciiu) AS contexto_empresa,
           v.modalidad::text, v.nivel_experiencia, v.descripcion, v.requisitos,
           array_remove(array_agg(DISTINCT tc.nombre || CASE WHEN cev.es_obligatoria THEN ' (obligatoria)' ELSE '' END), NULL) AS competencias
    FROM vacantes v
    JOIN empresas e ON e.id = v.id_empresa AND e.estado = 'aprobado'
    JOIN programas_afines_vacante pav ON pav.id_vacante = v.id
    JOIN academicos_egresado ae ON ae.id_programa = pav.id_programa
    JOIN egresados eg ON eg.id = ae.id_egresado
    LEFT JOIN competencias_exigidas_vacante cev ON cev.id_vacante = v.id
    LEFT JOIN taxonomia_competencias tc ON tc.id = cev.id_competencia
    WHERE v.estado = 'abierta' AND (eg.id = CAST(:eid AS uuid) OR eg.id_usuario = CAST(:uid AS uuid))
      AND {visible}
    GROUP BY v.id, e.id
    ORDER BY v.actualizado_en DESC NULLS LAST
    LIMIT 12
""".replace("{visible}", SQL_VISIBLE_PARA_EG)  # las vacantes exclusivas de convenio solo para su IES


async def retrieve_graduate_profile(session, current_user: dict) -> list[dict]:
    """Recupera carrera, institución, titular y competencias del egresado (sin PII de contacto)."""
    eid = str(current_user.get("id_entidad") or "00000000-0000-0000-0000-000000000000")
    uid = str(current_user.get("sub") or current_user.get("id") or "00000000-0000-0000-0000-000000000000")
    row = (await session.execute(sql(PERFIL_EGRESADO_SQL), {"eid": eid, "uid": uid})).fetchone()
    if not row:
        return []
    eg_id, actualizado, titular, ciudad, programa, nivel, ano_grado, institucion, competencias = row
    partes = []
    if programa:
        grado = f" ({nivel})" if nivel else ""
        inst_str = f" — {institucion}" if institucion else ""
        ano_str = f", cohorte {ano_grado}" if ano_grado else ""
        partes.append(f"Carrera / programa académico: {programa}{grado}{inst_str}{ano_str}.")
    if titular:
        partes.append(f"Titular profesional: {titular}.")
    if ciudad:
        partes.append(f"Ciudad de residencia: {ciudad}.")
    if competencias:
        partes.append("Competencias registradas en el perfil: " + ", ".join(competencias[:12]) + ".")
    if not partes:
        return []
    return [{
        "id": "perfil_egresado",
        "title": f"Perfil académico del egresado · {programa or 'Víncula'}",
        "text": "\n".join(partes),
        "stable_id": f"perfil:{eg_id}",
        "tipo": "perfil",
        "version": str(actualizado or "actual"),
        "procedencia": "Perfil académico registrado en Víncula",
        "permiso": "Del propio egresado; solo formación y competencias (sin datos de contacto)",
    }]


async def retrieve_vacancies(session, current_user: dict, query: str, limit: int = 2) -> list[dict]:
    """Vacantes reales afines al egresado, incluyendo sector y contexto de la empresa."""
    eid = str(current_user.get("id_entidad") or "00000000-0000-0000-0000-000000000000")
    uid = str(current_user.get("sub") or current_user.get("id") or "00000000-0000-0000-0000-000000000000")
    rows = (await session.execute(sql(VACANTES_AFINES_SQL), {"eid": eid, "uid": uid})).fetchall()
    docs = []
    for (
        vacante_id, actualizada, titulo, empresa,
        sector_economico, tamano_empresa, ciudad_empresa, contexto_empresa,
        modalidad, nivel, descripcion, requisitos, competencias,
    ) in rows:
        meta_empresa = ", ".join(p for p in [
            f"sector {sector_economico}" if sector_economico else "",
            f"tamaño {tamano_empresa}" if tamano_empresa else "",
            ciudad_empresa or "",
        ] if p)
        partes = [
            f"Vacante abierta en Víncula: {titulo} — {empresa}"
            + (f" ({meta_empresa})" if meta_empresa else "")
            + f" · Modalidad {modalidad}, nivel {nivel}."
        ]
        if contexto_empresa:
            partes.append(f"Contexto de la empresa: {str(contexto_empresa)[:400]}")
        if descripcion:
            partes.append(f"Descripción del cargo: {descripcion[:550]}")
        if requisitos:
            partes.append("Requisitos: " + "; ".join(str(r) for r in requisitos[:6]))
        if competencias:
            partes.append("Competencias exigidas: " + ", ".join(competencias[:10]))
        docs.append({"id": f"vac_{len(docs) + 1}", "title": f"Vacante en Víncula · {titulo} ({empresa})", "text": "\n".join(partes),
                     "stable_id": f"vac:{vacante_id}", "tipo": "vacante", "version": str(actualizada),
                     "procedencia": f"Vacante publicada en Víncula por {empresa}",
                     "permiso": "Oferta abierta visible para este egresado"})
    return rank_vacancy_docs(query, docs, limit=limit, fallback_top=is_interview_query(query))


def retrieve(query: str, cv_text: str = "", limit: int = 5) -> list[dict]:
    """BM25 por consulta, sin mezclar CV entre peticiones ni persistir documentos."""
    docs = list(knowledge()) + cv_chunks(cv_text)
    if not docs:
        return []
    counts = [Counter(tokens(d["title"] + " " + d["text"])) for d in docs]
    query_terms = set(tokens(query))
    df = Counter(term for count in counts for term in count)
    avg_length = sum(map(lambda c: sum(c.values()), counts)) / len(counts) or 1

    def score(index: int) -> float:
        count = counts[index]
        length = sum(count.values())
        return sum(
            math.log(1 + (len(docs) - df[term] + 0.5) / (df[term] + 0.5))
            * (count[term] * 2.2 / (count[term] + 1.2 * (0.25 + 0.75 * length / avg_length)))
            for term in query_terms if count[term]
        )

    ranked = sorted(((score(i), i) for i in range(len(docs))), key=lambda pair: (-pair[0], pair[1]))
    selected = [i for value, i in ranked if value > 0][:limit]
    if cv_text and not any(docs[i]["id"].startswith("cv_") for i in selected):
        cv_start = len(knowledge())
        cv_end = len(docs) - 1
        selected = selected[:max(0, limit - 3)] + [cv_start, (cv_start + cv_end) // 2, cv_end]
    selected = list(dict.fromkeys(selected))[:limit]
    return [describe(docs[i]) for i in selected]
