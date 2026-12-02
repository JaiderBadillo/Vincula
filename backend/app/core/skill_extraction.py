"""
Extracción de habilidades técnicas y blandas desde texto libre (RF-027), con la frase original como evidencia.

Reconoce el vocabulario de la taxonomía (palabra completa, sin tildes). Es determinista y local: no inventa
etiquetas, pero tampoco reconoce lo que no está en el vocabulario.
"""

import re
import unicodedata

from app.core.cv_sections import read_sections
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
    "Trabajo bajo presión": ("trabajo bajo presion", "trabajar bajo presion"),
    "Empatía": ("empatia", "empatico"),
    "Escucha activa": ("escucha activa",),
    "Proactividad": ("proactividad", "proactivo", "proactiva"),
    "Puntualidad": ("puntualidad", "puntual"),
    "Honestidad": ("honestidad", "honesto", "honesta"),
    "Resiliencia": ("resiliencia", "resiliente"),
    "Creatividad": ("creatividad", "creativo", "creativa"),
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


_LANGUAGES = {"ingles": "Inglés", "frances": "Francés", "portugues": "Portugués", "aleman": "Alemán", "italiano": "Italiano"}
_LANGUAGE = re.compile(rf"\b({'|'.join(_LANGUAGES)})\b[^.;\n]{{0,20}}?\b(a1|a2|b1|b2|c1|c2|nativo)\b")
_ADDRESS = re.compile(r"\S*(?:https?://|www\.|@|\.com\b|\.io/)\S*", re.I)  # un enlace o correo no es una habilidad
_LINKS = {"linkedin": re.compile(r"linkedin\.com/in/[\w%-]+", re.I), "github": re.compile(r"github\.com/[\w-]+", re.I)}


def extract_cv_data(text: str) -> dict:
    """Competencias y datos que la hoja de vida dice de forma literal (RF-005). Solo idiomas con nivel escrito."""
    text = unicodedata.normalize("NFKC", text or "")  # letras ligadas del PDF: «ﬁ» → «fi»
    languages = {}
    for line in text.splitlines():
        for name, level in _LANGUAGE.findall(normalize_text(line)):
            languages.setdefault(_LANGUAGES[name], "Nativo" if level == "nativo" else level.upper())
    links = {key: match.group(0) for key, pattern in _LINKS.items() if (match := pattern.search(text))}
    skills = extract_skills(_ADDRESS.sub(" ", text))
    sections = read_sections(text)
    # Lo que la sección de habilidades enumera con sus palabras, si el vocabulario no lo reconoció ya
    known = {normalize_text(s["nombre"]) for group in skills.values() for s in group}
    for item in sections["habilidades_listadas"]:
        clean = normalize_text(item["nombre"])
        # «Servicio al cliente» es la blanda «Orientación al cliente»: se nombra igual que en el vocabulario
        canonical = next((name for name, terms in SOFT_SKILLS.items() if any(contains_term(t, clean) for t in terms)), None)
        name, soft = (canonical, True) if canonical else (item["nombre"], item["blanda"])
        if normalize_text(name) not in known:
            known.add(normalize_text(name))
            skills["blandas" if soft else "tecnicas"].append({"nombre": name, "evidencia": item["evidencia"]})
    return {**skills, "idiomas": [{"nombre": n, "nivel": v} for n, v in languages.items()], "enlaces": links,
            "experiencia": sections["experiencia"]}
