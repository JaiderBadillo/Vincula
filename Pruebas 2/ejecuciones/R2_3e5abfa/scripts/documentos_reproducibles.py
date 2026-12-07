"""Segunda serie con bytes canónicos y huellas reproducibles, conservada separadamente."""
import datetime as dt
import hashlib
import json
import random
import time
from entorno import OUT,aislar
aislar()
from reportlab import rl_config
rl_config.invariant=1
from tests_integration.medir_documentos import LINES,cv_pdf,pensum_pdf
from app.modules.ai_engine.chat import extract_cv_text
import pymupdf
random.seed(7)
samples=[]
target=OUT/"referencia_ia"/"documentos"
target.mkdir(exist_ok=True)
for i in range(20):
    pages=1+i%3
    pdf=cv_pdf(pages,[0,0,0,200,400,600,700,800,900,1020][i%10])
    file=target/f"CV{i+1:02}.pdf"
    file.write_bytes(pdf)
    samples.append((file,pages,pdf))
rows=[]
for ronda in range(1,4):
    for file,pages,pdf in samples:
        utc=dt.datetime.now(dt.timezone.utc).isoformat()
        start=time.perf_counter()
        got=extract_cv_text(pdf)
        ms=(time.perf_counter()-start)*1000
        rows.append(dict(ronda=ronda,documento=file.name,sha256=hashlib.sha256(pdf).hexdigest(),
                         bytes=len(pdf),paginas=pages,utc=utc,ms=ms,correcto=all(t in got for t in LINES) and f"({pages}.30)" in got))
(OUT/"trazas/cv_archivados.json").write_text(json.dumps(rows,indent=2),encoding="utf-8")
for mode in ("texto","ocr"):
    pdf=pensum_pdf(mode=="ocr")
    (target/f"pensum_{mode}.pdf").write_bytes(pdf)
    with pymupdf.open(stream=pdf,filetype="pdf") as doc:
        doc[0].get_pixmap(matrix=pymupdf.Matrix(1.25,1.25)).save(OUT/f"capturas/pensum_{mode}.png")

