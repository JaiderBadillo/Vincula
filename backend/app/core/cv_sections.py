"""
Lectura por secciones de la hoja de vida (RF-005): experiencia laboral y lista de habilidades tal como
están escritas. Local y determinista: no envía nada fuera del servidor ni completa lo que la hoja no dice.

Sirve para hojas con títulos de sección ("EXPERIENCIA LABORAL", "HABILIDADES…"). Un diseño a dos
columnas puede llegar con el texto desordenado y entonces no se reconoce: se devuelve vacío, no adivinado.
"""

import re
import unicodedata

from app.core.skills_taxonomy import normalize_text


def _fold(text: str) -> str:
    """Minúsculas y sin tildes, carácter por carácter: las posiciones coinciden con el texto original."""
    return "".join(unicodedata.normalize("NFD", ch)[0].lower() for ch in text)

_MONTHS = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
           "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
           "ene": 1, "feb": 2, "mar": 3, "abr": 4, "may": 5, "jun": 6, "jul": 7, "ago": 8, "sep": 9, "sept": 9,
           "oct": 10, "nov": 11, "dic": 12}
_MONTH = "|".join(sorted(_MONTHS, key=len, reverse=True))
# Una fecha suelta: «diciembre de 2024», «06/2024», «2023», «junio» (sin año) o «actualidad».
_POINT = re.compile(
    rf"(?<![a-z])(?P<m>{_MONTH})\.?(?![a-z])(?:\s*(?:de\s+|del\s+)?(?P<y>(?:19|20)\d\d)(?!\d))?"
    rf"|(?<!\d)(?P<mm>0?[1-9]|1[0-2])\s*[/.-]\s*(?P<yy>(?:19|20)\d\d)(?!\d)"
    rf"|(?<!\d)(?P<oy>(?:19|20)\d\d)(?!\d)"
    rf"|(?P<now>actualidad|actualmente|presente|la fecha|hoy|vigente)"
)
_GAP = re.compile(r"^\s*(?:-|–|—|a|al|hasta|y)?\s*$")  # entre dos fechas de un rango solo cabe un separador

_HEADINGS = {
    "experiencia": r"(experiencia|trayectoria|historial)( laboral| profesional| de trabajo)?",
    "habilidades": r"(habilidades|competencias|conocimientos|aptitudes|herramientas)\b.*",
    "otra": r"(formacion|educacion|estudios|informacion academica|referencias|idiomas|perfil|sobre mi|acerca de mi|"
            r"contacto|datos personales|cursos|certificaciones|certificados|logros|intereses|proyectos|"
            r"voluntariado|premios|reconocimientos)\b.*",
}
_BULLET = re.compile(r"^\s*[•●▪◦·\-*–]\s*")
_SPLIT = re.compile(r"\s+(?:\||—|–|-|@)\s+|\s*\|\s*")
_SOFT_LABEL = re.compile(r"personal|blanda|interpersonal|social|actitud|human")


def _heading(line: str):
    clean = normalize_text(_BULLET.sub("", line)).strip(" :")
    if not clean or len(clean.split()) > 6:
        return None
    for name, pattern in _HEADINGS.items():
        if re.fullmatch(pattern, clean):
            return name
    return None


def _points(folded: str):
    out = []
    for m in _POINT.finditer(folded):
        if m["m"]:
            out.append({"m": _MONTHS[m["m"]], "y": m["y"], "now": False, "span": m.span()})
        elif m["mm"]:
            out.append({"m": int(m["mm"]), "y": m["yy"], "now": False, "span": m.span()})
        elif m["oy"]:
            out.append({"m": None, "y": m["oy"], "now": False, "span": m.span()})
        else:
            out.append({"m": None, "y": None, "now": True, "span": m.span()})
    return out


def parse_range(line: str):
    """«Diciembre 2024 – Septiembre de 2026», «06/2024 - Actualidad», «2021 - 2023», «Junio - agosto 2021»."""
    folded = _fold(line)
    pts = _points(folded)
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        if a["now"] or not _GAP.match(folded[a["span"][1]:b["span"][0]]):
            continue
        last = b
        # «Noviembre - enero 2021-2022»: el primer año es del inicio y el segundo del final
        if not a["y"] and b["y"] and i + 2 < len(pts) and pts[i + 2]["y"] and not pts[i + 2]["m"]                 and _GAP.match(folded[b["span"][1]:pts[i + 2]["span"][0]]):
            a, b, last = {**a, "y": b["y"]}, {**b, "y": pts[i + 2]["y"]}, pts[i + 2]
        start_year = a["y"] or (b["y"] if not b["now"] else None)  # «Junio - agosto 2021»
        if not start_year or (not b["now"] and not b["y"]):
            continue
        start = f"{start_year}-{a['m'] or 1:02d}"
        end = None if b["now"] else f"{b['y']}-{b['m'] or 12:02d}"
        if end and end < start:
            continue
        return {"inicio": start, "fin": end, "actual": b["now"],
                "aproximada": a["m"] is None or (not b["now"] and b["m"] is None),
                "span": (a["span"][0] if "span" in a else pts[i]["span"][0], last["span"][1])}
    return None


def _role_company(text: str):
    text = text.strip(" ,;:")
    if text.startswith("(") and text.endswith(")"):
        text = text[1:-1].strip()
    labeled = re.match(r"(?i)cargo\s*:\s*(.+)", text)
    if labeled:
        return labeled.group(1).strip(), ""
    parts = [p.strip(" ,;:") for p in _SPLIT.split(text, maxsplit=1) if p.strip(" ,;:")]
    if len(parts) == 2:
        return parts[0], parts[1]
    return text, ""


def _sections(text: str):
    current, out = None, {"experiencia": [], "habilidades": []}
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        name = _heading(line)
        if name:
            current = name if name in out else None
            continue
        if current:
            out[current].append(line)
    return out


def extract_experience(lines):
    entries, entry = [], None

    def close():
        if entry and entry.get("inicio") and (entry["cargo"] or entry["empresa"]):
            entry["descripcion"] = " ".join(entry.pop("_desc"))[:600]
            entries.append(entry)

    for line in lines:
        if _BULLET.match(line) or re.match(r"(?i)funciones\s*:", line):
            if entry is not None:
                entry["_desc"].append(re.sub(r"(?i)^funciones\s*:\s*", "", _BULLET.sub("", line)))
            continue
        dates = parse_range(line)
        rest = line
        if dates:
            a, b = dates.pop("span")
            rest = f"{line[:a]} {line[b:]}".strip(" ()-–|,")
        empresa_label = re.match(r"(?i)empresa\s*:\s*(.+)", line)
        if empresa_label and entry is not None:
            entry["empresa"] = empresa_label.group(1).strip()
            continue
        if dates and entry is not None and not entry.get("inicio") and len(re.sub(r"[\W\d_]", "", rest)) < 4:
            entry.update(dates)  # la línea de fechas que va debajo del cargo
            continue
        if re.match(r"(?i)cargo\s*:", line) and entry is not None and not entry["cargo"]:
            entry["cargo"] = _role_company(line)[0]
            continue
        if entry is not None and entry.get("_desc") and not dates and not entry.get("inicio"):
            entry["_desc"].append(line)  # continúa una función partida en dos renglones
            continue
        close()
        has_text = len(re.sub(r"[\W\d_]", "", rest)) >= 4
        role, company = _role_company(rest) if has_text else ("", "")
        entry = {"cargo": role[:120], "empresa": company[:120], "inicio": None, "fin": None,
                 "actual": False, "aproximada": False, "_desc": [], "evidencia": line[:200]}
        if dates:
            entry.update(dates)
    close()
    return entries


def _join_wrapped(lines):
    """Une el renglón que sigue en minúscula: la lista de la hoja continuaba en la línea de abajo."""
    out = []
    for line in lines:
        body = line.strip()
        if out and body[:1].islower() and not out[-1].endswith((".", ":")):
            out[-1] = f"{out[-1]} {body}"
        else:
            out.append(body)
    return out


def extract_listed_skills(lines):
    """Lo que la sección de habilidades enumera, tal cual: «Herramientas digitales: Excel, Word y …»."""
    found, label = [], ""
    for line in _join_wrapped(lines):
        body = _BULLET.sub("", line)
        head, sep, items = body.partition(":")
        if sep:
            label = head
        elif "," not in body and len(body.split()) <= 6:
            label = body  # subtítulo en su propia línea: «Logística y Bodega»
            continue
        else:
            items = body
        soft = bool(_SOFT_LABEL.search(normalize_text(label)))
        for item in re.split(r",|;|\s+y\s+|\s+e\s+", items):
            name = re.sub(r"^(excelente|buen|buena|alto|alta|manejo de|manejo|uso de|dominio de|capacidad para)\s+", "",
                          item.strip(" .·"), flags=re.I)
            if 2 <= len(name) <= 40 and len(name.split()) <= 5 and re.search(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]", name):
                found.append({"nombre": name[0].upper() + name[1:], "blanda": soft, "evidencia": line[:200]})
    return found


def read_sections(text: str) -> dict:
    sections = _sections(text or "")
    return {"experiencia": extract_experience(sections["experiencia"]),
            "habilidades_listadas": extract_listed_skills(sections["habilidades"])}
