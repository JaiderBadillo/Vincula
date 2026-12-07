"""Consolida casos, cláusulas y observaciones. Un ensayo de componente solo acredita su aserción."""
import collections
import csv
import datetime as dt
import json
import math
import re
import statistics
from entorno import OUT
def data(name):
    return json.loads((OUT/name).read_text(encoding="utf-8"))
def read(name):
    with (OUT/name).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))
def csvw(name,rows):
    if not rows:
        return
    with (OUT/name).open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def dump(name,rows):
    (OUT/name).write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf-8")
env=data("ambiente.json"); date=env["fecha"]
requirements={r["requisito"]:r for r in read("requisitos_fdc125.csv")}
assert len(requirements)==54
catalog=[];runs=[];trace=[]; counters=collections.Counter();samples=[];defects=[]
families="AUT AUT AUT PERF ARCH EMP EMP VAC VAC POST MATCH POST NOT NLP REP VAC VAC POST POST PERF PERF EMP SEG POST PERF VAC NLP VAC AUT PERF VAC POST PERF ACC PRIV AUT RAG RAG RAG ARCH NLP EMP".split()
nonfun={1:"DOC",2:"SEG",3:"SEG",4:"AUT",6:"SEG",7:"SEG",8:"ACC",9:"COMP",10:"RES",11:"ARCH",12:"RES",13:"PRIV"}
def fam(code):
    t,n=code.split("-");return families[int(n)-1] if t=="RF" else nonfun[int(n)]
def add(family,req,name,expected,actual,status,ev,steps,simulation="",metric="",threshold="",stamp=None,judge=None,defect="",objective=None):
    counters[family]+=1
    cid=f"CP-{family}-{counters[family]:03}"
    oe=objective or {"DOC":"OE1 OE2 OE6","ACC":"OE2 OE6","COMP":"OE2 OE6","MATCH":"OE3 OE6","NLP":"OE5 OE6","REP":"OE5 OE6","RAG":"OE4 OE6","INT":"OE2 OE6"}.get(family,"OE6")
    target=req.split()[0] if req else None
    catalog.append(dict(caso_id=cid,familia=family,objetivo_ids=oe,requisito_ids=req,clausula_criterio=expected,modulo=family,nombre=name,prioridad=requirements.get(target,{}).get("prioridad") or "Según protocolo",precondiciones="Entorno local de ambiente.json; consultar instrumento o fixture indicado",datos_id=ev, pasos=steps,entrada=name,resultado_esperado=expected,metrica=metric,umbral=threshold,fuente_umbral=("F-DC-125 / "+req if threshold else ""),ejecutor_previsto="Autores" if family=="INT" else "Automatización / autores revisan"))
    runs.append(dict(ejecucion_id=OUT.name,caso_id=cid,fecha_hora=stamp or date,version=env["commit"][:7]+" + árbol local",entorno_id="LOCAL-QA",herramienta_version="ambiente.json",ejecutor="Automatización local" if status in ["APROBADO","FALLIDO"] else "",simulaciones=simulation,entrada_real=name if status in ["APROBADO","FALLIDO"] else "",resultado_obtenido=actual,estado=status,juicio_criterio=judge or {"APROBADO":"CUMPLE el caso","FALLIDO":"INCUMPLE el caso"}.get(status,"NO_DETERMINABLE"),evidencia_rutas=ev,defecto_id=defect,revisor="Pendiente",observaciones="Alcance limitado a la condición indicada"))
    for code in req.split():
        trace.append(dict(objetivos=oe,requisito=code,pagina=requirements[code]["pagina_inicio"],clausula_o_asercion=expected,caso_id=cid,estado=status,alcance=name))
    return cid

# Las asociaciones se hacen por función de negocio. Los módulos auxiliares quedan como regresiones adicionales.
groups={
"test_account_settings":"PRIV RF-035","test_additional_graduate_profile":"PERF RF-004","test_advisor_access":"SEG RF-023","test_candidate_profile":"POST RF-012","test_company_activity":"SEG RNF-006","test_contact_privacy":"PRIV RF-035","test_convenios":"EMP RF-022","test_convenios_varios":"EMP RF-022","test_copilot_resilience":"RES RNF-010","test_curriculum_traceability":"NLP RF-041","test_cv_analysis":"ARCH RF-005","test_document_corrections":"EMP RF-007","test_document_provenance":"PERF RF-025","test_document_storage":"ARCH RF-005","test_embedding_text":"MATCH RF-011","test_graduate_chat":"RAG RF-037","test_graduate_interview":"RAG RF-039","test_graduate_real_profile":"PERF RF-004","test_hiring_phase":"POST RF-012","test_institutions_structure":"EMP RF-042","test_moderation":"VAC RF-016","test_notifications":"NOT RF-013","test_password_reset":"AUT RF-029","test_program_outcomes":"NLP RF-014","test_public_vacancy_routes":"VAC RF-009","test_registration_consent":"PRIV RF-035","test_semantic_match":"MATCH RF-011","test_superadmin_rejection":"EMP RF-007","test_transactional_notifications":"NOT RF-013","test_vacancy_update":"VAC RF-008","test_activacion":"AUT RF-001","test_embudo":"POST RF-019","test_favoritas":"VAC RF-031","test_recomendador_filtros":"MATCH RF-011","test_vencimientos":"NOT RF-022","closingDate":"VAC RF-017","cvSuggestions":"RAG RF-038","excelExport":"REP RF-015","platformAnalytics":"POST RF-019","session":"AUT RNF-004","vacancyEdit":"VAC RF-008","vacancySkillSuggestions":"VAC RF-008"}
summ={}
for group in ("backend","integracion","frontend"):
    file=f"logs/{group}.json";ls=data(file)["casos"]
    summ[group]=dict(collections.Counter(x["estado"] for x in ls))
    for r in ls:
        parts=r["nombre"].split(".")
        mod=parts[1] if group=="integracion" else parts[0]
        m=groups.get(mod,"EXT")
        if mod=="test_privacidad_sesiones_auditoria":
            m={"Sesiones":"AUT RNF-004","Permisos":"SEG RF-023","Auditoria":"SEG RNF-006","Supresion":"PRIV RNF-013"}[parts[2]]
        if mod=="test_account_settings":
            if "google" in r["nombre"]:m="AUT RF-003"
            if "password" in r["nombre"]:m="AUT RF-002"
        if "cookie_expiracion_rotacion_reutilizacion_y_salida" in r["nombre"]:
            m="AUT RNF-004 RF-036"
        if mod=="test_copilot_resilience" and any(word in r["nombre"] for word in ("presupuesto","cancela","429")):
            m="RES RNF-012 RNF-010"
        family,_,req=m.partition(" ")
        desc=r["nombre"].split(" / ")[-1] if group=="frontend" else parts[-1].removeprefix("test_").replace("_"," ")
        add(family,req,desc,"Aserciones del caso "+r["nombre"],r["detalle"] or "Todas las aserciones ejecutadas sin error",r["estado"],file,"Ejecutar scripts/suites.py "+group+"; localizar el método "+r["nombre"],{"frontend":"Datos de prueba en Node","backend":"Dobles según el método citado","integracion":"PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica"}[group],stamp=r["fecha"])
def rowmetric(cid,ident,r,op,layer,ms,ok,**kw):
    item=dict(ejecucion_id=OUT.name,caso_id=cid,muestra_id=ident,ronda=r,operacion=op,capa=layer,inicio_utc="",duracion_ms=ms,tiempo_primer_contenido_ms="",estado_http="",exito_funcional=ok,error_tipo="",concurrencia=1,cache_estado="",arranque_frio="",calentamiento=False,documento_id="",bytes="",paginas="",proveedor="",modelo="",modo_degradado="")
    item.update(kw);samples.append(item)
def stats(vals):
    s=sorted(vals)
    return dict(n=len(s),min_ms=min(s),mediana_ms=statistics.median(s),p95_ms=s[math.ceil(len(s)*.95)-1],max_ms=max(s)) if s else {"n":0}
roll=[]
for r in (1,2,3):
    subset=[x for x in data("trazas/cv.json") if x["ronda"]==r]
    st=stats([x["ms"] for x in subset if x["correcto"]]);st.update(operacion="CV",ronda=r,errores=sum(not x["correcto"] for x in subset))
    roll.append(st)
    passed=st["n"]==20 and st["p95_ms"]<=5000
    cid=add("ARCH","RNF-011",f"Extracción de texto, ronda {r}","Recuperar las tres líneas de referencia y marca final de cada CV. P95 ≤ 5 s",str(st),"APROBADO" if passed else "FALLIDO","trazas/cv.json","scripts/pilotos.py; agrupar por ronda","Procesamiento local en memoria, sin carga ni guardado","P95","≤ 5000 ms")
    for i,x in enumerate(subset,1):
        rowmetric(cid,i,r,"Texto de CV","extracción",x["ms"],x["correcto"],inicio_utc=x["utc"],documento_id=x["documento"],bytes=x["bytes"],paginas=x["paginas"])
for x in data("trazas/cv_invalidos.json"):
    add("ARCH","RF-005",x["nombre"],"Rechazar entrada inválida con HTTPException 400",str(x["obtenido"]),"APROBADO" if x["obtenido"]==400 else "FALLIDO","trazas/cv_invalidos.json","scripts/pilotos.py; invocar extract_cv_text")
for mode in ("texto","ocr"):
    p=f"trazas/pensum_{mode}.json";x=data(p); result=x.get("resultado",{}).get("total_subjects")
    ok=result==24
    cid=add("ARCH","RF-040","Lectura de 24 entradas de asignaturas, "+mode,"Identificar 4 semestres y 24 entradas impresas (se repiten 8 nombres)",f"{result} entradas; {x['ms']/1000:.2f} s","APROBADO" if ok and x["resultado"]["total_semesters"]==4 else "FALLIDO",p,"scripts/pilotos.py; generar 4 columnas con 6 entradas","PDF sintético",defect="" if ok else "D-01")
    if not ok:
        defects.append(dict(id="D-01",caso=cid,hallazgo=f"Pénsum escaneado: {result} entradas de 24",impacto="La malla extraída pierde ubicaciones de asignaturas repetidas",reproducir="Generar pensum_pdf(True) y comparar entradas por semestre",estado="Abierto; verificar otro escaneo y revisión por semestre",evidencia=p))
    rowmetric(cid,1,1,"Pénsum "+mode,"documento",x["ms"],ok)
nlp=data("trazas/nlp.json")
st=stats([x["ms"] for x in nlp]);st.update(operacion="NLP",ronda=1,errores=0);roll.append(st)
cid=add("NLP","RF-027","Procesamiento de un fragmento de vacante por llamada, 20 textos","Completar cada extracción en menos de 5 s",str(st),"APROBADO" if st["max_ms"]<5000 else "FALLIDO","trazas/nlp.json","scripts/pilotos.py; extract_skills sobre 20 fragmentos","Taxonomía local","máximo","< 5000 ms")
for x in nlp:
    rowmetric(cid,x["id"],1,"Extracción NLP","función",x["ms"],True,inicio_utc=x["utc"],documento_id=x["id"])
arch=data("trazas/arquitectura.json");pairs=arch["pares_bidireccionales"]
cid=add("DOC","RNF-001","Dependencias entre dominios del backend","Ausencia de ciclos entre módulos de dominio",f"{len(pairs)} pares con importaciones en ambos sentidos","FALLIDO" if pairs else "APROBADO","trazas/arquitectura.json","scripts/inventario.py; inspeccionar las importaciones estáticas entre dominios","Incluye importaciones diferidas dentro de funciones",defect="D-02" if pairs else "")
if pairs:
    defects.append(dict(id="D-02",caso=cid,hallazgo=f"{len(pairs)} pares de dominios con dependencias mutuas",impacto="Se incumple la independencia acíclica entre dominios exigida en RNF-001",reproducir="Seguir ambas importaciones de cada par en el inventario",estado="Abierto; revisar límites y excepciones",evidencia="trazas/arquitectura.json"))
for marca in ("Chrome","Edge","Chromium"):
    path=f"trazas/{marca}.json"
    for width in (320,768,1440):
        for route in ("/login","/registro-egresado"):
            ls=[x for x in data(path) if x["ancho"]==width and x["ruta"]==route]
            good=all(x.get("resultado") and x["resultado"]["documento"]<=width and not x.get("errores_js") for x in ls) and bool(ls)
            first=ls[0]
            cid=add("ACC","RNF-008 RNF-009",f"{marca} {width}px {route}","Campos visibles sin desborde horizontal ni excepciones de JavaScript",f"{len(ls)} navegación(es), foco inicial al pulsar Tab: {first.get('primer_foco')}, controles sin nombre: {first.get('controles_sin_nombre')}","APROBADO" if good else "FALLIDO",path+" | "+first.get("captura",""),"scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo","Frontend real, tráfico exterior bloqueado")
            for x in ls:
                rowmetric(cid,x["repeticion"],1,route,"navegador "+marca,x.get("resultado",{}).get("ms",""),bool(x.get("resultado")))
for role,req in (("admin_ies","RF-014"),("egresado","RF-009")):
    times=[x for x in data("trazas/roles.json") if x["rol"]==role]
    st=stats([x["ms"] for x in times if x.get("correcto")]);st.update(operacion="Pantalla "+role,ronda=1,errores=sum(not x["correcto"] for x in times));roll.append(st)
    threshold=2000 if role=="admin_ies" else 10000
    ok=st["n"]==10 and st["max_ms"]<threshold
    cid=add("REN",req,"Navegación autenticada "+role,"Ver sección de resultados del programa o primera vacante sintética",str(st),"APROBADO" if ok else "FALLIDO","trazas/roles.json | capturas/flujo_"+role+".png","scripts/flujo_roles.py; navegar tras login y esperar contenido visible","100 vacantes, Chrome local","máximo","< "+str(threshold)+" ms")
    for i,x in enumerate(times,1):
        rowmetric(cid,i,1,role,"navegador",x.get("ms",""),x["correcto"])
http=data("trazas/http.json")
for op,req,limit in (("catalogo","RF-009",10000),("modalidad","RF-028",1000),("recomendaciones","RF-011",200)):
    sub=[x for x in http if x["operacion"]==op and x["fase"]=="serie"]
    for r in (1,2,3):
        seq=[x for x in sub if x["ronda"]==r]
        measured=[x for x in seq if not x["calentamiento"]]
        good=[x for x in measured if not x["error"]]
        st=stats([x["ms"] for x in good]);st.update(operacion="HTTP "+op,ronda=r,errores=len(measured)-len(good));roll.append(st)
        vect=op=="recomendaciones"
        if vect:
            v=stats([x["vector_ms"] for x in good if x["vector_ms"] is not None]);v.update(operacion="Tramo vectorial",ronda=r,errores=len(measured)-v["n"]);roll.append(v)
        ok=(v["n"]==100 and v["p95_ms"]<limit) if vect else (st["n"]==100 and st["max_ms"]<limit)
        cid=add("REN",req,f"{op} ronda {r}",("P95 del tramo vectorial" if vect else "Máximo HTTP entre consulta y recepción")+" por debajo del criterio",str(v if vect else st),"APROBADO" if ok else "FALLIDO","trazas/http.json","scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas","Vectores sintéticos precargados; SQL y coseno de la aplicación" if vect else "Datos sintéticos, servicio HTTP y BD reales","P95" if vect else "máximo","< "+str(limit)+" ms")
        for i,x in enumerate(seq):
            for layer,val in [("HTTP",x["ms"])]+([("consulta vectorial",x["vector_ms"])] if x["vector_ms"] is not None else []):
                rowmetric(cid,i,r,op,layer,val,not x["error"],inicio_utc=x["inicio_utc"],estado_http=x["estado_http"],error_tipo=x["error"] or "",calentamiento=x["calentamiento"])
for vu in (1,5,10):
    ls=[x for x in http if x["fase"]=="carga" and x["concurrencia"]==vu]
    measured=[x for x in ls if not x["calentamiento"]];good=[x for x in measured if not x["error"]]
    st=stats([x["ms"] for x in good]);st.update(operacion=f"Carga {vu} usuarios",ronda=1,errores=len(measured)-len(good),solicitudes_s=len(measured)/120);roll.append(st)
    cid=add("REN","RF-009 RF-028",f"Carga local con {vu} usuarios","Verificar que cada respuesta contenga vacantes y que el filtro corresponda",str(st),"APROBADO" if good and len(good)==len(measured) else "FALLIDO","trazas/http.json","scripts/rendimiento.py; 30 s de calentamiento y 120 s medidos, pausa de 1 s","Mezcla alternada de catálogo y modalidad",judge="Función evaluada; capacidad institucional NO_DETERMINABLE")
    for i,x in enumerate(ls):
        rowmetric(cid,i,1,x["operacion"],"HTTP carga",x["ms"],not x["error"],concurrencia=vu,inicio_utc=x["inicio_utc"],estado_http=x["estado_http"],error_tipo=x["error"] or "",calentamiento=x["calentamiento"])

