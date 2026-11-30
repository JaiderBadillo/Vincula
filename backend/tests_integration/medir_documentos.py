"""
RF-027 y RNF-011 en LOCAL con documentos SINTÉTICOS (sin red, sin base de datos).

    python -m tests_integration.medir_documentos

Mide: habilidades desde texto libre; 20 PDF de CV (1 a 3 páginas, hasta 5 MB) separando controles del archivo
y extracción de texto; y, aparte, pénsums con texto y escaneados (OCR). No mide la carga ni el guardado en Storage.
"""

import io
import json
import os
import platform
import random
import statistics
import time

os.environ["DATABASE_URL"] = "postgresql+asyncpg://nadie@127.0.0.1:1/ninguna"

from PIL import Image, ImageDraw  # noqa: E402
from reportlab.lib.utils import ImageReader  # noqa: E402
from reportlab.pdfgen import canvas  # noqa: E402

from app.main import app  # noqa: E402,F401
from app.core.skill_extraction import extract_skills  # noqa: E402
from app.modules.ai_engine.chat import MAX_PDF_BYTES, extract_cv_text  # noqa: E402
from app.services.pensum_extractor import PensumPDFExtractor  # noqa: E402

LINES = ["Experiencia: reorganicé el inventario de la bodega usando Excel y SQL.",
         "Habilidades: Python, PostgreSQL, AutoCAD, trabajo en equipo y liderazgo.",
         "Formación: Ingeniería Industrial, 2025. Proyecto de grado sobre tiempos y movimientos."]
SUBJECTS = ["Cálculo Diferencial", "Programación de Computadores", "Bases de Datos", "Redes de Datos",
            "Estadística Aplicada", "Gestión de Proyectos", "Contabilidad General", "Logística y Suministro"]


def noise_image(side):
    return Image.frombytes("RGB", (side, side), random.randbytes(side * side * 3))


def cv_pdf(pages, image_side):
    buffer = io.BytesIO()
    document = canvas.Canvas(buffer)
    for page in range(pages):
        for i in range(30):
            document.drawString(40, 790 - i * 18, f"{LINES[i % 3]} ({page + 1}.{i + 1})")
        if image_side and page == 0:
            document.drawImage(ImageReader(noise_image(image_side)), 450, 40, 100, 100)
        document.showPage()
    document.save()
    return buffer.getvalue()


def pensum_pdf(scanned):
    buffer = io.BytesIO()
    document = canvas.Canvas(buffer, pagesize=(842, 595))
    if scanned:
        image = Image.new("RGB", (1684, 1190), "white")
        draw = ImageDraw.Draw(image)
        for semester in range(4):
            draw.text((80 + semester * 400, 80), f"SEMESTRE {semester + 1}", fill="black", font_size=34)
            for i in range(6):
                draw.text((80 + semester * 400, 170 + i * 90), SUBJECTS[(semester + i) % 8][:22], fill="black", font_size=28)
        document.drawImage(ImageReader(image), 0, 0, 842, 595)
    else:
        for semester in range(4):
            document.drawString(40 + semester * 200, 560, f"SEMESTRE {semester + 1}")
            for i in range(6):
                document.drawString(40 + semester * 200, 520 - i * 40, SUBJECTS[(semester + i) % 8][:28])
    document.save()
    return buffer.getvalue()


def timed(function, *args):
    started = time.perf_counter()
    try:
        function(*args)
        return (time.perf_counter() - started) * 1000, None
    except Exception as exc:  # noqa: BLE001
        return (time.perf_counter() - started) * 1000, f"{type(exc).__name__}: {getattr(exc, 'detail', exc)}"[:120]


def summary(name, samples, sizes=None):
    times = [t for t, _ in samples]
    errors = [e for _, e in samples if e]
    p95 = statistics.quantiles(times, n=100, method="inclusive")[94] if len(times) > 1 else times[0]
    row = {"operacion": name, "muestras": len(times), "errores": len(errors), "p50_ms": round(statistics.median(times), 1),
           "p95_ms": round(p95, 1), "max_ms": round(max(times), 1)}
    if sizes:
        row["kb"] = f"{min(sizes) // 1024}-{max(sizes) // 1024}"
    if errors:
        row["primer_error"] = errors[0]
    print(json.dumps(row, ensure_ascii=False))


def file_checks(data):
    assert data.startswith(b"%PDF-") and len(data) <= MAX_PDF_BYTES


def main():
    random.seed(7)
    short = " ".join(LINES)
    long = (short + " ") * (20000 // len(short))
    summary(f"RF-027 texto de {len(short)} caracteres", [timed(extract_skills, short) for _ in range(50)])
    summary(f"RF-027 texto de {len(long)} caracteres", [timed(extract_skills, long) for _ in range(20)])

    sides = [0, 0, 0, 200, 400, 600, 700, 800, 900, 1020]  # imágenes incrustadas para acercarse a 5 MB sin pasarlo
    documents = [cv_pdf(1 + i % 3, sides[i % 10]) for i in range(20)]
    sizes = [len(d) for d in documents]
    summary("RNF-011 controles del archivo (20 CV)", [timed(file_checks, d) for d in documents], sizes)
    summary("RNF-011 extracción de texto (20 CV)", [timed(extract_cv_text, d) for d in documents], sizes)

    for scanned, name in ((False, "Pénsum con texto"), (True, "Pénsum escaneado (OCR local)")):
        data = pensum_pdf(scanned)
        results, found = [], []
        for _ in range(5):
            results.append(timed(lambda d=data: found.append(PensumPDFExtractor.extract_from_bytes(d).get("total_subjects", 0))))
        summary(f"{name}: {max(found, default=0)} de 24 asignaturas reconocidas", results, [len(data)])
    print(json.dumps({"entorno": f"{platform.system()} {platform.release()}, Python {platform.python_version()}",
                      "concurrencia": 1}))


if __name__ == "__main__":
    main()
