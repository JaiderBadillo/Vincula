"""
Extracción de habilidades técnicas y blandas desde texto libre (RF-027), con la frase original como evidencia.

Reconoce el vocabulario de la taxonomía (palabra completa, sin tildes). Es determinista y local: no inventa
etiquetas, pero tampoco reconoce lo que no está en el vocabulario.
"""

import re

from app.core.skills_taxonomy import KNOWLEDGE_FAMILIES, SUBJECT_KEYWORD_RULES, contains_term, normalize_text

SOFT_SKILLS = {
    "Trabajo en equipo": ("trabajo en equipo", "trabajar en equipo", "colaboracion", "colaborativo"),
    "Comunicación asertiva": ("comunicacion asertiva", "habilidades de comunicacion", "comunicacion efectiva", "comunicativo"),
    "Liderazgo": ("liderazgo", "liderar", "lidere"),
    "Pensamiento crítico": ("pensamiento critico", "analisis critico", "capacidad de analisis"),
    "Resolución de problemas": ("resolucion de problemas", "resolver problemas", "solucion de problemas"),
    "Adaptabilidad": ("adaptabilidad", "adaptacion al cambio", "flexibilidad"),
    "Orientación al cliente": ("orientacion al cliente", "atencion al cliente", "servicio al cliente"),
    "Organización y planeación": ("planeacion", "planificacion", "organizado", "gestion del tiempo"),
}

_TECHNICAL = {normalize_text(name): name
              for family in KNOWLEDGE_FAMILIES.values()
              for name in [*family["canonical_skills"], *family["tools"]] if len(name) > 1}


_PHRASES = sorted({*_TECHNICAL, *(normalize_text(k) for words, _ in SUBJECT_KEYWORD_RULES for k in words)}, key=len, reverse=True)


def _evidence(text: str, terms) -> str:
    for sentence in re.split(r"(?<=[.;:\n])\s+|\n", text):
        clean = normalize_text(sentence)
        if any(contains_term(term, clean) for term in terms):
            return sentence.strip()[:200]
    return ""


def extract_skills(text: str) -> dict:
    clean = normalize_text(text or "")

    def on_its_own(term):
        """No cuenta si solo aparece dentro de una expresión más larga ("redes" en "redes sociales")."""
        rest = clean
        for phrase in _PHRASES:
            if phrase != term and contains_term(term, phrase):
                rest = rest.replace(phrase, " ")
        return contains_term(term, rest)

    soft_terms = {term for terms in SOFT_SKILLS.values() for term in terms}
    technical = [{"nombre": name, "evidencia": _evidence(text, (key,))}
                 for key, name in _TECHNICAL.items()
                 if contains_term(key, clean) and on_its_own(key) and key not in soft_terms]
    soft = [{"nombre": name, "evidencia": _evidence(text, terms)}
            for name, terms in SOFT_SKILLS.items() if any(contains_term(term, clean) for term in terms)]
    return {"tecnicas": technical, "blandas": soft}
