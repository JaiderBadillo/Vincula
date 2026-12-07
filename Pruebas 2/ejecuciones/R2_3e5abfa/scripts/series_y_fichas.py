import csv
import datetime as dt
import hashlib
import json
import math
import platform
import re
import subprocess
import unicodedata
from pathlib import Path
from collections import defaultdict
from reportlab.graphics.shapes import Drawing,Line,String,Rect,Circle,PolyLine
from reportlab.graphics import renderPDF
from reportlab.lib import colors
import pymupdf
from entorno import OUT, ROOT

def readcsv(name):
    with (OUT/name).open(newline="",encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))
def dump(name,data):
    (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
def data(name):
    return json.loads((OUT/name).read_text(encoding="utf-8"))
cat=readcsv("catalogo_casos.csv"); runs={r["caso_id"]:r for r in readcsv("ejecuciones.csv")}
text=["# Fichas de casos","", "Las rutas y el método identificado permiten reproducir cada aserción. Los pasos para preparar y restaurar el entorno están en LEEME.md.",""]
for c in cat:
    r=runs[c["caso_id"]]
    text.extend([f"## {c['caso_id']} · {c['nombre']}","",f"- Objetivo y requisito: {c['objetivo_ids']} / {c['requisito_ids'] or 'Regresión adicional del producto'}.",
        f"- Preparación: {c['precondiciones']}.",f"- Entrada y pasos: {c['pasos']}.",f"- Resultado esperado: {c['resultado_esperado']}.",f"- Observado: {r['resultado_obtenido']}.",f"- Estado: {r['estado']}.",f"- Condiciones: {r['simulaciones'] or 'Véase el protocolo de la familia'}.",f"- Evidencia: {r['evidencia_rutas']}.",""])
(OUT/"fichas_casos.md").write_text("\n".join(text),encoding="utf-8")
groups=defaultdict(list)
for r in data("trazas/http.json"):
    groups[(r["fase"],r["operacion"],r["concurrencia"],r["ronda"],r["calentamiento"])].append(r)
timings=[]
for (phase,op,vu,round_,warm),rows in groups.items():
    success=[r["ms"] for r in rows if not r["error"]]
    errors=[r["ms"] for r in rows if r["error"]]
    first=min(dt.datetime.fromisoformat(r["inicio_utc"]).timestamp() for r in rows)
    end=max(dt.datetime.fromisoformat(r["inicio_utc"]).timestamp()+r["ms"]/1000 for r in rows)
    window=(30 if warm else 120) if phase=="carga" else end-first
    import statistics
    timings.append(dict(fase=phase,operacion=op,concurrencia=vu,ronda=round_,calentamiento=warm,n=len(rows),n_exitos=len(success),
        mediana_ms=statistics.median(success) if success else None,p95_ms=sorted(success)[math.ceil(len(success)*.95)-1] if success else None,
        max_ms=max(success,default=None),errores=len(errors),tasa_error=len(errors)/len(rows),tiempos_error_ms=errors,
        solicitudes_s=len(rows)/window,ventana_s=window))
dump("series_por_operacion.json",timings)

