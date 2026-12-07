"""Contrasta la ronda nueva con los registros originales usando nombre y oráculo."""
import csv
import hashlib
import json
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from entorno import ROOT, OUT

BASE = ROOT/"Pruebas/ejecuciones/20261130-214936-04aeeaf"
REV = BASE.parent/"20261201-065452-f49dac8-revision"
DEST = OUT.parents[1]

def j(folder, path):
    return json.loads((folder/path).read_text(encoding="utf-8-sig"))

def csvrows(folder, path):
    with (folder/path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def save(path, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def cases(folder):
    catalog = csvrows(folder, "catalogo_casos.csv")
    runs = {x["caso_id"]: x for x in csvrows(folder,"ejecuciones.csv")}
    result = {}
    for c in catalog:
        key = (c["nombre"],c["resultado_esperado"])
        assert key not in result, key
        result[key] = c | runs[c["caso_id"]]
    assert len(result) == len(runs)
    return result

def msrows():
    series = {}
    for folder, cold in [(BASE,REV),(OUT,OUT)]:
        dd = defaultdict(list)
        for r in j(folder,"trazas/http.json"):
            if r["calentamiento"]: continue
            op = r["operacion"]
            key = f'{op} · ronda {r["ronda"]}' if r["fase"]=="serie" else f'Carga {r["concurrencia"]} usuarios'
            dd[key].append(None if r["error"] else r["ms"])
            if r["fase"]=="serie" and op=="recomendaciones":
                dd[f'Tramo vectorial · ronda {r["ronda"]}'].append(None if r["error"] else r["vector_ms"])
        for r in j(folder,"trazas/roles.json"):
            dd["Pantalla "+r["rol"]].append(r.get("ms") if r.get("correcto") else None)
        for browser in ["Chrome","Edge","Chromium"]:
            for r in j(folder,"trazas/"+browser+".json"):
                dd[f'{browser} {r["ancho"]} {r["ruta"]}'].append(r.get("resultado",{}).get("ms") if not r.get("error") else None)
        for r in j(folder,"trazas/cv.json"):
            dd[f'CV · ronda {r["ronda"]}'].append(r["ms"] if r["correcto"] else None)
        for r in j(folder,"trazas/nlp.json"): dd["Habilidades por fragmento"].append(r["ms"])
        for r in j(cold,"arranque_frio.json")["muestras"]:
            for key,label in [("proceso_a_respuesta_ms","Arranque hasta catálogo"),("primera_peticion_http_ms","Primera petición al catálogo")]:
                dd[label].append(r.get(key) if r["correcto"] else None)
        series[folder] = dd
    rows=[]
    for op in sorted(set(series[BASE])|set(series[OUT])):
        row={"operacion":op}
        for folder,k in [(BASE,"r1"),(OUT,"r2")]:
            raw=series[folder][op]
            vals=sorted(v for v in raw if v is not None)
            d={"n":len(raw),"errores":len(raw)-len(vals),"min_ms":min(vals) if vals else None,"mediana_ms":statistics.median(vals) if vals else None,"p95_ms":vals[math.ceil(.95*len(vals))-1] if vals else None,"max_ms":max(vals) if vals else None}
            row.update({k+"_"+key:round(v,2) if v is not None else "" for key,v in d.items()})
        b,a=row["r1_mediana_ms"],row["r2_mediana_ms"]
        row["cambio_mediana_pct"]=round((a/b-1)*100,1) if b and a!="" else ""
        rows.append(row)
    return rows

def main():
    a,b=cases(BASE),cases(OUT)
    cross=[]
    for key in dict.fromkeys([*a,*b]):
        x,y=a.get(key,{}),b.get(key,{})
        old,new=x.get("estado",""),y.get("estado","")
        transition="NUEVO" if not x else "SOLO RONDA 1" if not y else old+" → "+new
        cross.append(dict(nombre=key[0],criterio=key[1],caso_r1=x.get("caso_id",""),estado_r1=old,caso_r2=y.get("caso_id",""),estado_r2=new,contraste=transition,evidencia_r2=y.get("evidencia_rutas","")))
    save(DEST/"Comparacion_por_caso.csv",cross)
    oldids={x["caso_r1"]:x for x in cross if x["caso_r1"]}
    newids={r["caso_id"]:r for r in b.values()}
    defects=[]
    for d in csvrows(REV,"Defectos_formato_02.csv"):
        case=oldids[d["caso_id"]]
        r=newids.get(case["caso_r2"],{})
        defects.append(dict(id=d["defecto_id"],severidad=d["severidad"],hallazgo=d["descripcion"],ronda_1=d["obtenido"],ronda_2=r.get("resultado_obtenido","Sin caso equivalente"),dictamen={"APROBADO":"Corrección verificada","FALLIDO":"Se reproduce"}.get(r.get("estado"),"Sin verificar"),caso_r2=r.get("caso_id",""),evidencia=r.get("evidencia_rutas","")))
    save(DEST/"Reevaluacion_defectos.csv",defects)
    cl=[]
    for c in csvrows(REV,"Cotejo_104_clausulas.csv"):
        links=[oldids[k] for k in c["casos"].split()]
        cl.append(dict(clausula=c["clausula"],criterio=c["criterio"],juicio_historico_r1=c["juicio_tecnico"],limite_documentado_r1=c["fundamento_y_limite"],casos_vinculados_r2=" | ".join(r["caso_r2"]+" "+r["estado_r2"] for r in links),evidencia_r2=" | ".join(sorted({p for r in links for p in r["evidencia_r2"].split(" | ") if p})),revision_academica_r2="Pendiente; los estados describen casos vinculados."))
    assert len(cl)==104
    save(DEST/"Trazabilidad_104_clausulas.csv",cl)
    timings=msrows()
    save(DEST/"Comparacion_tiempos.csv",timings)
    changes={r["ruta_relativa"] for r in csvrows(OUT,"fuentes_sha256.csv") if hashlib.sha256((ROOT/r["ruta_relativa"]).read_bytes()).hexdigest()!=r["sha256"]}
    (OUT/"control_fuentes_final.json").write_text(json.dumps({"archivos_con_cambio_desde_inventario":sorted(changes)},ensure_ascii=False,indent=2),encoding="utf-8")
    print(dict(Counter(r["contraste"] for r in cross)),str(changes))
if __name__=="__main__":
    main()
