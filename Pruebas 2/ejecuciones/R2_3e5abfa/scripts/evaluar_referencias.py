"""Calcula las métricas desde etiquetas de consenso ya revisadas; conserva ND."""
import csv
import json
import math
import statistics
import unicodedata
from entorno import OUT
def read(f):
    with f.open(encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))
def normal(s):
    return " ".join("".join(c for c in unicodedata.normalize("NFKD",s.casefold()) if not unicodedata.combining(c)).split())
def divide(a,b):
    return a/b if b else None
human=OUT/"evaluacion_humana"
runs=read(OUT/"trazas/ranking_local.csv")
labels=read(human/"ranking_consenso.csv")
judgments={(r["perfil"],r["vacante"]):int(r["relevancia_0_1_2"]) for r in labels if r["relevancia_0_1_2"] in ("0","1","2")}
def gain(vals):
    return sum((2**v-1)/math.log2(i+2) for i,v in enumerate(vals))
ranking=[]
for p in sorted({r["perfil"] for r in runs}):
    group=sorted((r for r in runs if r["perfil"]==p),key=lambda r:(-float(r["puntaje_local"]),r["vacante"]))
    vals=[judgments.get((p,r["vacante"])) for r in group]
    if len(vals)==10 and None not in vals:
        ranking.append(dict(perfil=p,precision3=sum(v==2 for v in vals[:3])/3,ndcg3=divide(gain(vals[:3]),gain(sorted(vals,reverse=True)[:3]))))
nlp={r["id"]:r for r in json.loads((OUT/"trazas/nlp.json").read_text(encoding="utf-8"))}
stats=[]
for r in read(human/"nlp_consenso.csv"):
    tag=r["habilidades_esperadas_separadas_por_barra"].strip()
    if r["documento"] not in nlp or not tag:
        continue
    expected=set() if tag=="NINGUNA" else {normal(x) for x in tag.split("|")}
    out=nlp[r["documento"]]["salida"]
    pred={normal(v["nombre"] if isinstance(v,dict) else v) for g in out.values() for v in g}
    stats.append((len(expected&pred),len(pred-expected),len(expected-pred)))
totals=None
if stats:
    tp,fp,fn=map(sum,zip(*stats))
    totals=dict(tp=tp,fp=fp,fn=fn,precision=divide(tp,tp+fp),exhaustividad=divide(tp,tp+fn),f1=divide(2*tp,2*tp+fp+fn))
print(json.dumps(dict(ranking_por_perfil=ranking,perfiles_con_etiquetas=len(ranking),nlp_documentos=len(stats),nlp_micro=totals),ensure_ascii=False,indent=2))

