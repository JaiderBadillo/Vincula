"""retest.py <code_dir> <label> : scanned pensum with a font that has accents; no network, no database."""
import io, json, os, sys, time, unicodedata, ast
from pathlib import Path

os.environ["DATABASE_URL"] = "postgresql+asyncpg://nadie@127.0.0.1:1/ninguna"
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / sys.argv[1] / "backend"))

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from app.services.pensum_extractor import PensumPDFExtractor

SUBJECTS = ["Cálculo Diferencial", "Programación de Computadores", "Bases de Datos", "Redes de Datos",
            "Estadística Aplicada", "Gestión de Proyectos", "Contabilidad General", "Logística y Suministro"]


def pdf(kind):
    buffer = io.BytesIO()
    doc = canvas.Canvas(buffer, pagesize=(842, 595))
    if kind == "texto":
        for s in range(4):
            doc.drawString(40 + s * 200, 560, f"SEMESTRE {s + 1}")
            for i in range(6):
                doc.drawString(40 + s * 200, 520 - i * 40, SUBJECTS[(s + i) % 8][:28])
    else:
        image = Image.new("RGB", (1684, 1190), "white")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 24)
        widest = max(draw.textlength(n, font=font) for n in SUBJECTS)
        assert widest < 350, widest  # columns are 400 px apart
        for s in range(4):
            draw.text((80 + s * 400, 80), f"SEMESTRE {s + 1}", fill="black", font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 34))
            for i in range(6):
                draw.text((80 + s * 400, 170 + i * 90), SUBJECTS[(s + i) % 8], fill="black", font=font)
        image.save(HERE / "imagen_corregida.png")
        doc.drawImage(ImageReader(image), 0, 0, 842, 595)
    doc.save()
    data = buffer.getvalue()
    (HERE / f"pensum_{kind}_corregido.pdf").write_bytes(data)
    return data


norm = lambda s: " ".join(unicodedata.normalize("NFC", s).casefold().split())
out = {"codigo": sys.argv[2]}
for kind in ("texto", "ocr"):
    data = pdf(kind)
    runs = []
    for _ in range(3):
        t = time.perf_counter()
        res = PensumPDFExtractor.extract_from_bytes(data)
        runs.append((time.perf_counter() - t) * 1000)
    sem = {s["semester_number"]: s["subjects"] for s in res["semesters"]}
    rows = []
    for s in range(4):
        got = sem.get(s + 1, [])
        for i in range(6):
            exp = SUBJECTS[(s + i) % 8]
            act = got[i]["name"] if i < len(got) else ""
            rows.append([s + 1, i + 1, exp, act, norm(exp) == norm(act)])
    out[kind] = {"ms": [round(x) for x in runs], "semestres": res["total_semesters"], "asignaturas": res["total_subjects"],
                 "exactos": sum(r[4] for r in rows), "distintos": [(r[2], r[3]) for r in rows if not r[4]],
                 "habilidades": sorted(res["unique_skills_detected"]), "herramientas": sorted(res["unique_tools_detected"])}
(HERE / f"resultado_{sys.argv[2]}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for kind in ("texto", "ocr"):
    r = out[kind]
    print(sys.argv[2], kind, r["semestres"], "sem", r["asignaturas"], "asig", r["exactos"], "/24 exactos",
          len(r["habilidades"]), "hab", len(r["herramientas"]), "herr", r["ms"], "ms")
    for d in sorted(set(r["distintos"])):
        print("   ", d)
print("habilidades texto-ocr:", sorted(set(out["texto"]["habilidades"]) ^ set(out["ocr"]["habilidades"])))
print("herramientas texto-ocr:", sorted(set(out["texto"]["herramientas"]) ^ set(out["ocr"]["herramientas"])))
