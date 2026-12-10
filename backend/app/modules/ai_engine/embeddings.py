"""
Vectores semánticos de perfiles y vacantes (RF-011).

- Modelo y versión quedan guardados con cada vector; si cambian el modelo, la dimensión, la forma de armar el
  texto o los datos de origen (hash), el vector se recalcula antes de usarse. Nunca se compara uno caducado.
- La similitud es el coseno entre el vector del perfil y el de la vacante (distancia coseno = 1 - similitud).
- Apagado por defecto (EMBEDDINGS_ENABLED=false): encenderlo envía el texto del perfil, sin nombre ni contacto,
  al proveedor. Apagado o sin respuesta, la afinidad se calcula solo con reglas y así se declara.

shortcut: vectores en real[] y coseno en Python (suficiente para miles de vacantes); si el catálogo pasa de
unas 5.000, migrar a pgvector con índice HNSW.
"""

import hashlib
import logging
import math
import time
from operator import mul

import httpx
from sqlalchemy import text

from app.core.circuit import CircuitBreaker
from app.core.config import settings
from app.modules.ai_engine.redaction import redact_contact

logger = logging.getLogger(__name__)

TEXT_VERSION = "t2"  # subir si cambia profile_text o vacancy_text (t2: incluye la experiencia del perfil)
BATCH = 100
PROVIDER_TIMEOUT = 8.0
breaker = CircuitBreaker()


def version() -> str:
    return f"{settings.EMBEDDINGS_MODEL}/{settings.EMBEDDINGS_DIM}/{TEXT_VERSION}"


def enabled() -> bool:
    return settings.EMBEDDINGS_ENABLED and bool(settings.GEMINI_API_KEY)


def _join(*parts) -> str:
    flat = []
    for part in parts:
        flat += part if isinstance(part, (list, tuple)) else [part]
    return "\n".join(str(p).strip() for p in flat if p and str(p).strip())[:6000]


def profile_text(graduate, skills: list) -> str:
    """Solo datos profesionales: sin nombre, documento, correo, teléfono ni dirección."""
    extra = graduate.perfil_adicional or {}
    experience = [_join(e.get("role") or e.get("cargo"), e.get("description") or e.get("descripcion"))
                  for e in extra.get("experience") or [] if isinstance(e, dict)]  # misma clave que guarda el perfil
    programs = [a.programa.nombre for a in graduate.academicos or [] if a.programa]
    return _join(graduate.titular_profesional, programs, skills, graduate.biografia, experience)


def vacancy_text(vacancy) -> str:
    requirements = vacancy.requisitos if isinstance(vacancy.requisitos, list) else [vacancy.requisitos]
    skills = [c.competencia.nombre for c in vacancy.competencias or [] if c.competencia]
    return _join(vacancy.titulo, vacancy.categoria, vacancy.descripcion, requirements, skills)


async def embed(texts: list) -> list:
    """Llama al proveedor. Sustituible en pruebas."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{settings.EMBEDDINGS_MODEL}:batchEmbedContents"
    vectors = []
    async with httpx.AsyncClient(timeout=PROVIDER_TIMEOUT) as client:
        for start in range(0, len(texts), BATCH):
            body = {"requests": [{"model": f"models/{settings.EMBEDDINGS_MODEL}", "content": {"parts": [{"text": redact_contact(t)}]},
                                  "taskType": "SEMANTIC_SIMILARITY", "outputDimensionality": settings.EMBEDDINGS_DIM}
                                 for t in texts[start:start + BATCH]]}
            response = await client.post(url, headers={"x-goog-api-key": settings.GEMINI_API_KEY}, json=body)
            response.raise_for_status()
            vectors += [item["values"] for item in response.json()["embeddings"]]
    return vectors


def cosine(a, b) -> float:
    norm = math.sqrt(sum(map(mul, a, a))) * math.sqrt(sum(map(mul, b, b)))
    return sum(map(mul, a, b)) / norm if norm else 0.0


async def _refresh(db, items: dict) -> None:
    """items: {(tipo, id): texto}. Recalcula solo lo nuevo o cambiado."""
    hashes = {key: hashlib.sha256(value.encode()).hexdigest() for key, value in items.items()}
    stored = (await db.execute(text("""SELECT tipo, id_entidad, hash_texto, version FROM vectores_ia
        WHERE id_entidad = ANY(:ids)"""), {"ids": [key[1] for key in items]})).all()
    current = {(r.tipo, r.id_entidad) for r in stored
               if r.version == version() and r.hash_texto == hashes.get((r.tipo, r.id_entidad))}
    stale = [key for key, value in items.items() if key not in current and value]
    if not stale:
        return
    if breaker.retry_after():
        raise RuntimeError("proveedor de vectores en espera")
    try:
        vectors = await embed([items[key] for key in stale])
    except Exception:
        breaker.failure()
        raise
    breaker.success()
    await db.execute(text("""INSERT INTO vectores_ia (tipo, id_entidad, version, hash_texto, vector)
        VALUES (:t, :i, :v, :h, :x)
        ON CONFLICT (tipo, id_entidad) DO UPDATE SET version = :v, hash_texto = :h, vector = :x, actualizado_en = now()"""),
        [{"t": key[0], "i": key[1], "v": version(), "h": hashes[key], "x": vector} for key, vector in zip(stale, vectors)])


async def similarities(db, graduate, skills: list, vacancies: list):
    """({id_vacante: coseno}, milisegundos de la consulta vectorial). ({}, None) si no hay vectores."""
    if not enabled() or not vacancies:
        return {}, None
    items = {("egresado", graduate.id): profile_text(graduate, skills)}
    items.update({("vacante", v.id): vacancy_text(v) for v in vacancies})
    try:
        async with db.begin_nested():
            await _refresh(db, items)
        started = time.perf_counter()
        rows = (await db.execute(text("""SELECT tipo, id_entidad, vector FROM vectores_ia
            WHERE version = :v AND ((tipo = 'egresado' AND id_entidad = :g) OR (tipo = 'vacante' AND id_entidad = ANY(:ids)))"""),
            {"v": version(), "g": graduate.id, "ids": [v.id for v in vacancies]})).all()
        mine = next((r.vector for r in rows if r.tipo == "egresado"), None)
        result = {r.id_entidad: cosine(mine, r.vector) for r in rows if mine and r.tipo == "vacante"}
        return result, round((time.perf_counter() - started) * 1000, 2)
    except Exception as exc:  # noqa: BLE001  (proveedor, cuota o migración ausente)
        logger.warning("Afinidad vectorial no disponible: tipo=%s", type(exc).__name__)
        return {}, None
