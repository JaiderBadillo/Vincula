"""Verifica el paquete nuevo, sus archivos de evidencia y ambas versiones del informe."""
import hashlib
from collections import Counter
import re
import zipfile
import pymupdf
from docx import Document
from contraste import DEST, OUT, BASE, csvrows, j
from pathlib import Path

cases=csvrows(OUT,"ejecuciones.csv")
cat=csvrows(OUT,"catalogo_casos.csv")
s=j(OUT,"resumen_metricas.json")
assert len(cases)==len(cat)==s["casos"]==len({r["caso_id"] for r in cases})
assert Counter(r["estado"] for r in cases)==s["estados"]
for row in cases:
    for filename in row["evidencia_rutas"].split(" | "):
        assert not filename or (OUT/filename).is_file(),(row["caso_id"],filename)
for a in 'backend integracion frontend'.split():
    before = {r["nombre"] for r in j(BASE,"logs/"+a+".json")["casos"]}
    after = {r["nombre"] for r in j(OUT,"logs/"+a+".json")["casos"]}
    assert before<=after,(a,before-after)
cross=csvrows(DEST,"Comparacion_por_caso.csv")
assert sum(bool(row["caso_r1"]) for row in cross)==len(csvrows(BASE,"ejecuciones.csv"))
assert all(row["caso_r2"] for row in cross)
assert len(csvrows(DEST,"Reevaluacion_defectos.csv"))==5
assert len(csvrows(DEST,"Trazabilidad_104_clausulas.csv"))==104
assert len(csvrows(OUT,"trazas/fidelidad_ocr.csv"))==24
for r in csvrows(OUT,'trazabilidad.csv'):
    if 'caso_id' in r: assert r['caso_id'] in {item['caso_id'] for item in cases}
assert not j(OUT,"control_fuentes_final.json")["archivos_con_cambio_desde_inventario"]
for b in ["Chrome","Edge","Chromium"]:assert len(j(OUT,f"trazas/{b}.json"))==33
assert len(j(OUT,"trazas/faq.json"))==6
assert len(j(OUT,"arranque_frio.json")["muestras"])==3
for name in ('backend','integracion','frontend'):
    assert j(OUT,'logs/'+name+'.json')['salida']==0
for f in (OUT/'muestras_excel').glob('*.xlsx'):
    with zipfile.ZipFile(f) as z: assert z.testzip() is None
with pymupdf.open(DEST/'Informe_Pruebas_2.pdf') as p:
    titles=["Informe comparativo","Reevaluación","Pantallas y servidor","API, documentos","Evidencia y contraste"]
    assert len(p)==len(titles),[(idx+1,page.get_text()[:55]) for idx,page in enumerate(p)]
    for page,title in zip(p,titles): assert title.lower() in page.get_text().lower(),title
    assert sum(len(page.get_images()) for page in p)>0
doc=Document(DEST/'Informe_Pruebas_2.docx')
assert len(doc.tables)==6 and len(doc.inline_shapes)==1,(len(doc.tables),len(doc.inline_shapes))
assert len(csvrows(OUT,"requisitos_fdc125.csv"))==54
print(f"{len(cases)} casos, {len(cross)} filas comparadas, 5 defectos históricos, 54 requisitos, 104 cláusulas, 5 páginas PDF. Evidencias comprobadas.")
man=DEST/"Manifiesto_SHA256.txt"
files=sorted(p for p in DEST.rglob("*") if p.is_file() and p!=man and "__pycache__" not in p.parts)
def digest(p):
    with p.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()
man.write_text("".join(f"{digest(p)}  {p.relative_to(DEST).as_posix()}\n" for p in files),encoding="utf-8")
for line in man.read_text(encoding="utf-8").splitlines():
    sha,name=line.split("  ",1);assert digest(DEST/name)==sha
print(f"{len(files)} archivos verificados por SHA-256.")
