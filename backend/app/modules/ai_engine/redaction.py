"""
Quita datos de contacto e identificación antes de enviar texto al proveedor de IA (Gemini).

Es minimización, no anonimización: el nombre de la persona y el resto del texto siguen yendo tal cual.
shortcut: reglas por patrón (correo, teléfono, documento y perfiles de redes); no detecta nombres
propios ni direcciones. Si se requiere anonimizar de verdad, usar un detector de entidades (NER).
"""

import re

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
SOCIAL = re.compile(r"(?i)\b(?:https?://)?(?:[a-z]{2,3}\.)?(?:linkedin\.com/in|facebook\.com|instagram\.com|wa\.me)/[^\s)\]]+")
# Número tras una etiqueta de documento: «C.C. 1.096.065.488», «cédula: 1096065488», «NIT 900.123.456-7».
DOCUMENT = re.compile(
    r"(?i)\b(?:c\.?\s?c\.?|c[ée]dula(?:\s+de\s+ciudadan[ií]a)?|documento(?:\s+de\s+identidad)?|t\.?\s?i\.?|nit|pasaporte)"
    r"(?:\s*(?:no\.?|n[°º]\.?|#|:))?\s*\d[\d.\s-]{4,}\d"
)
# Candidato a teléfono: dígitos con espacios, puntos, guiones o paréntesis. Sin «$» delante (montos).
NUMBER = re.compile(r"(?<![\w$.,/])\+?\(?\d[\d ().-]{5,}\d(?![\w/])")
NOT_PHONE = (
    re.compile(r"^(?:19|20)\d{2}\s*[-–]\s*(?:(?:19|20)\d{2}|\d{2})$"),  # rango de años: 2019 - 2023
    re.compile(r"^\d{4}-\d{2}-\d{2}$|^\d{2}-\d{2}-\d{4}$"),  # fechas
    re.compile(r"^\d{1,3}(?:\.\d{3})+$"),  # 2.400.000: monto; un documento así solo se oculta con su etiqueta
)


def _phone(match: re.Match) -> str:
    text = match.group(0)
    digits = sum(ch.isdigit() for ch in text)
    if not 7 <= digits <= 15 or any(p.match(text.strip()) for p in NOT_PHONE):
        return text
    return "[teléfono]"


def redact_contact(text: str) -> str:
    if not text:
        return text
    text = EMAIL.sub("[correo]", text)
    text = SOCIAL.sub("[perfil personal]", text)
    text = DOCUMENT.sub("[documento]", text)
    return NUMBER.sub(_phone, text)
