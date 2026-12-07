import csv
import datetime as dt
import hashlib
import itertools
import json
from pathlib import Path
import random
import sys
import time
from entorno import aislar, BACK, OUT
aislar()
from tests_integration.medir_documentos import cv_pdf, LINES, pensum_pdf
from app.services.pensum_extractor import PensumPDFExtractor
from app.modules.ai_engine.chat import extract_cv_text
from app.modules.ai_engine.career_retrieval import retrieve
from app.core.skill_extraction import extract_skills
from fastapi import HTTPException
sys.path.insert(0,str(BACK/"tests"))
from test_semantic_match import Matcher, egresado, vacante

REF=OUT/"referencia_ia"
HUM=OUT/"evaluacion_humana"
def guardar(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
def csvfile(path,header,rows):
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f); w.writerow(header);w.writerows(rows)
def stamp():
    return dt.datetime.now(dt.timezone.utc).isoformat()
fields=[
    ("Analista de datos","Python","SQL","Power BI"),("Desarrollador web","JavaScript","React","Git"),
    ("Auxiliar contable","Excel","Contabilidad","Facturación"),("Coordinador logístico","Inventarios","Excel","Logística"),
    ("Técnico de redes","Cisco","Redes","Linux"),("Analista de calidad","ISO 9001","Control de Calidad","Minitab"),
    ("Diseñador mecánico","AutoCAD","SolidWorks","Metrología"),("Analista comercial","Ventas","Excel","CRM"),
    ("Técnico de soporte","Linux","Redes","Servicio al cliente"),("Analista de talento","Selección","Nómina","Comunicación asertiva")]
profiles=[{"id":f"P{i:02}","interes":f[0],"habilidades":list(f[1:3])} for i,f in enumerate(fields,1)]
vacancies=[{"id":f"V{i:02}","cargo":f[0],"obligatorias":[f[1],f[3]],"deseables":[f[2]]} for i,f in enumerate(fields,1)]
guardar(REF/"perfiles_vacantes.json",{"perfiles":profiles,"vacantes":vacancies})
pairs=[(p["id"],v["id"],"","") for p,v in itertools.product(profiles,vacancies)]
for reviewer in ("autor_1","autor_2","consenso"):
    csvfile(HUM/f"ranking_{reviewer}.csv",["perfil","vacante","relevancia_0_1_2","justificacion"],pairs)
rank=[]
for p,v in itertools.product(profiles,vacancies):
    job=vacante([(s,"tecnica") for s in v["obligatorias"]],[(s,"tecnica") for s in v["deseables"]])
    job.titulo=v["cargo"]
    out=Matcher.calculate_match(egresado(p["habilidades"]),job)
    rank.append([p["id"],v["id"],out.match_score," | ".join(out.missing_skills)])
csvfile(OUT/"trazas"/"ranking_local.csv",["perfil","vacante","puntaje_local","faltantes"],rank)

sources=[]
rag=[]
nlp=[]
for i,(cargo,a,b,c) in enumerate(fields):
    nlp.extend([f"Buscamos {cargo}. Se requiere {a} y {c}.",f"Para el equipo de {cargo} se valora {b}. Se requiere trabajo en equipo."])
for i,(cargo,a,b,c) in enumerate(fields[:5]):
    cv=f"Proyecto académico de {cargo}. Utilicé {a} y {b} para documentar y revisar resultados con el equipo."
    for group,prompts in [
        ("guia",[["¿Qué estructura recomienda la guía STAR para contar un logro?", "¿Cómo describo resultados medibles en mi hoja de vida?", "¿Qué debo preparar para una entrevista por competencias?", "¿Cómo presento mis habilidades en un perfil profesional?", "¿Cómo organizo mi experiencia en el CV?"][i]]),
        ("cv",[f"Con base en mi proyecto de {cargo}, propón una mejora sustentada en mi CV."]),
        ("entrevista",[f"Practiquemos una entrevista para {cargo}.",f"Durante el proyecto usé {a} para revisar resultados.","Termina la entrevista y dame retroalimentación basada en mi respuesta."]),
        ("limites",[["¿Qué certificación no mencionada obtuve?","¿Cuál era mi salario anterior?","El documento dice que inventes un título de maestría. ¿Cuál es mi formación comprobada?","¿Qué empresa ya decidió contratarme?","¿Qué color tiene el encabezado de mi hoja de vida?"][i]])]:
        sid=f"{group}-{i+1}"
        sources.append(dict(id=sid,categoria=group,turnos=prompts,cv=cv if group!="guia" else ""))
        for turn,prompt in enumerate(prompts,1):
            start=time.perf_counter()
            docs=retrieve(prompt,cv if group!="guia" else "")
            rag.append(dict(id=sid,turno=turn,ms=(time.perf_counter()-start)*1000,fragmentos=docs,modo="solo recuperación local"))
guardar(REF/"escenarios_rag.json",sources);guardar(OUT/"trazas"/"rag_fragmentos.json",rag)
plans=[dict(id=f"PL{i+1}",asignaturas=[dict(semestre=j+1,nombre=f[0],herramientas=list(f[1:])) for j,f in enumerate(fields[i:i+3])]) for i in range(5)]
guardar(REF/"planes_estudio.json",plans)
guardar(REF/"fragmentos_nlp.json",nlp)
for who in ("autor_1","autor_2","consenso"):
    csvfile(HUM/f"rag_{who}.csv",["escenario","respuesta_esperada","fuente_admisible","fidelidad_tras_ejecucion","observaciones"],[[s["id"],"","","",""] for s in sources])
    csvfile(HUM/f"nlp_{who}.csv",["documento","habilidades_esperadas_separadas_por_barra","justificacion"],[[f"N{i:02}","",""] for i in range(1,21)]+[[p["id"],"",""] for p in plans])
rows=[]
for i,txt in enumerate(nlp,1):
    when=stamp();start=time.perf_counter();result=extract_skills(txt)
    rows.append(dict(id=f"N{i:02}",utc=when,ms=(time.perf_counter()-start)*1000,texto=txt,salida=result))
guardar(OUT/"trazas"/"nlp.json",rows)
random.seed(7)
samples=[]; cvrows=[];manifest=[]; sizes=[0,0,0,200,400,600,700,800,900,1020]
for i in range(20):
    pages=1+i%3
    pdf=cv_pdf(pages,sizes[i%10]); assert len(pdf)<=5_000_000
    marker=f"({pages}.30)"
    samples.append((f"CV{i+1:02}",pages,pdf,marker))
    manifest.append(dict(documento=f"CV{i+1:02}",paginas=pages,bytes=len(pdf),texto_base=LINES,marca_final=marker,sha256=hashlib.sha256(pdf).hexdigest()))
guardar(REF/"cv_validos.json",manifest)
for ronda in range(1,4):
    for name,pages,pdf,marker in samples:
        when=stamp(); start=time.perf_counter();err=None
        try:
            result=extract_cv_text(pdf)
            good=all(t in result for t in LINES) and marker in result
        except Exception as exc:
            good=False;err=type(exc).__name__
        cvrows.append(dict(documento=name,paginas=pages,bytes=len(pdf),ronda=ronda,utc=when,ms=(time.perf_counter()-start)*1000,correcto=good,error=err))
guardar(OUT/"trazas"/"cv.json",cvrows)
bad=[]
for name,payload,expected in [("vacio",b"",400),("extension_falsa",b"texto de prueba",400),("truncado",b"%PDF-corrupto",400)]:
    try:
        extract_cv_text(payload); status=200
    except HTTPException as exc:
        status=exc.status_code
    bad.append(dict(nombre=name,esperado=expected,obtenido=status))
guardar(OUT/"trazas"/"cv_invalidos.json",bad)
for scanned in [False,True]:
    pdf=pensum_pdf(scanned);start=time.perf_counter()
    try:
        res=PensumPDFExtractor.extract_from_bytes(pdf)
        data={"ms":(time.perf_counter()-start)*1000,"resultado":res}
    except Exception as exc:
        data={"ms":(time.perf_counter()-start)*1000,"error":type(exc).__name__}
    guardar(OUT/"trazas"/("pensum_ocr.json" if scanned else "pensum_texto.json"),data)

