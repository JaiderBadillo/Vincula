"""Genera las dos versiones del mismo informe desde las trazas de la ronda."""
import statistics
from pathlib import Path
from xml.sax.saxutils import escape
from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak, Image
from contraste import BASE, REV, DEST, j, csvrows
from entorno import OUT
from collections import Counter

pdf=DEST/"Informe_Pruebas_2.pdf"
doc=Document()
sec=doc.sections[0];sec.left_margin=Cm(2);sec.right_margin=Cm(2);sec.top_margin=Cm(2);sec.bottom_margin=Cm(2)
sec.header.paragraphs[0].text="VÍNCULA   /   ASEGURAMIENTO DE CALIDAD"
sec.footer.paragraphs[0].text="Proyecto Víncula  ·  Segunda ronda de pruebas"
doc.styles["Normal"].font.name="Calibri";doc.styles["Normal"].font.size=Pt(10)
story=[]
ink="#163E43";green="#056354";pale="#E8F2EF"
def sty(name,size,leading,fg=ink,font="Helvetica",space=0):
    return ParagraphStyle(name,fontName=font,fontSize=size,leading=leading,textColor=colors.HexColor(fg),spaceAfter=space,alignment=TA_LEFT)
title=sty("title",23,27,ink,"Helvetica-Bold",10); base=sty("p",10.5,15,ink,"Helvetica",8); small=sty("small",8.8,12.2,ink,"Helvetica",5)
sub=sty("sub",14,18,green,"Helvetica-Bold",6)
def para(s,mini=False):
    story.append(Paragraph(escape(s),small if mini else base));doc.add_paragraph(s)
def heading(s,main=False):
    story.append(Paragraph(escape(s),title if main else sub));doc.add_heading(s,level=1 if main else 2)
def newpage():
    story.append(PageBreak());doc.add_page_break()
def table(headers,rows,widths):
    material=[headers,*rows]
    tt=doc.add_table(rows=0,cols=len(headers));tt.autofit=False
    for col,width in zip(tt.columns,widths):col.width=Cm(width*0.1)
    data=[]
    for i,row in enumerate(material):
        cells=tt.add_row().cells; rr=[]
        for cell,val,width in zip(cells,row,widths):
            t=str(val);cell.width=Cm(width*0.1);pq=cell.paragraphs[0];pq.paragraph_format.space_after=Pt(3);u=pq.add_run(t);u.bold=i==0;u.font.size=Pt(9)
            u.font.color.rgb=RGBColor.from_string("FFFFFF" if i==0 else "163E43")
            shade=OxmlElement('w:shd');shade.set(qn('w:fill'),"056354" if i==0 else ("EFF5F3" if i%2 else "FFFFFF"));cell._tc.get_or_add_tcPr().append(shade)
            rr.append(Paragraph(escape(t),sty("cell",9.1,12,"#FFFFFF" if i==0 else ink,"Helvetica-Bold" if i==0 else "Helvetica")))
        data.append(rr)
    obj=Table(data,colWidths=[x*mm for x in widths],repeatRows=1,hAlign="LEFT")
    obj.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor(green)),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.HexColor("#F0F5F3"),colors.white]),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6)]))
    story.extend([obj,Spacer(1,9)])
def fmt(x,n=0):
    if x is None or x=="":return "s/d"
    return f"{float(x):.{n}f}".replace(".",",")
def noteimg(name,label):
    p=OUT/"capturas"/name
    if not p.is_file():return
    h=Image(str(p));w=116*mm;h.drawHeight=w*h.imageHeight/h.imageWidth;h.drawWidth=w;h.hAlign="LEFT"
    story.extend([h,Spacer(1,3)]);doc.add_picture(str(p),width=Cm(11.6));para(label,True)

stats=[j(k,"resumen_metricas.json") for k in (BASE,OUT)]
old,new=stats
states=new["estados"]
cross=csvrows(DEST,"Comparacion_por_caso.csv"); defects=csvrows(DEST,"Reevaluacion_defectos.csv")
times={r["operacion"]:r for r in csvrows(DEST,"Comparacion_tiempos.csv")}
repeated=sum(bool(r["caso_r1"] and r["caso_r2"]) for r in cross); added=sum(not r["caso_r1"] for r in cross)
fixed=sum(d["dictamen"]=="Corrección verificada" for d in defects)
others=[r for r in cross if r["estado_r2"]=="FALLIDO" and r["estado_r1"]!="FALLIDO"]
heading("Pruebas 2 · Informe comparativo",True)
para("Proyecto Víncula  |  1 de diciembre de 2026  |  Versión local 3e5abfa con cambios de trabajo",True)
heading("Resultado de la repetición")
para(f"Se volvieron a registrar {repeated} de los {old['casos']} casos de la primera campaña y se incorporaron {added} casos. En la segunda ronda se verificó la corrección de {fixed} de los cinco defectos originales. Los dos fallos críticos de integridad se volvieron a probar contra PostgreSQL.")
table(["Resultado del caso","Pruebas 1","Pruebas 2"],[[label,old["estados"].get(k,0),states.get(k,0)] for k,label in [("APROBADO","Aprobado"),("FALLIDO","Fallido"),("BLOQUEADO","Bloqueado"),("NO_EJECUTADO","Sin ejecutar")]]+[["Total registrado",old["casos"],new["casos"]]], [78,42,42])
heading("Cobertura ejecutada")
table(["Suite","Aprobados R1","Aprobados R2"],[[label,old["suites"][k].get("APROBADO",0),new["suites"][k].get("APROBADO",0)] for k,label in [("backend","Backend"),("integracion","API y PostgreSQL"),("frontend","Frontend")]], [78,42,42])
para("También se reprodujeron los ensayos específicos de flujos de negocio, OCR, recuperación de fragmentos, corpus de habilidades, ranking local, correo capturado, perfil, navegadores, usuarios concurrentes y arranque en frío.")
para("La compilación de producción del frontend terminó correctamente. La carpeta de la primera ronda se utilizó como referencia. Los 22 PDF archivados (20 hojas de vida y dos pénsums) son idénticos a los de la primera ronda según sus huellas SHA-256.",True)
newpage()
heading("Reevaluación de los cinco defectos",True)
rows=[
["D-03 · Crítica","La API aceptó y guardó una experiencia con fin anterior al inicio (HTTP 200).","HTTP 422. Al releer el perfil, el intervalo inválido estaba ausente."],
["D-04 · Crítica","La edición de vacante aceptó un salario mínimo negativo y alteró el valor guardado.","HTTP 422. La consulta posterior a PostgreSQL devolvió el salario original."],
["D-01 · Media","El OCR recuperó 8 de 24 entradas del pénsum escaneado.","Se obtuvieron 24 entradas distribuidas en cuatro semestres en la muestra escaneada."],
["D-05 · Media","El correo de descarte omitió el comentario del reclutador.","El buzón de ensayo capturó el comentario en la notificación al egresado correcto."],
]
for code in ["D-03","D-04","D-01","D-05"]:
    assert next(x for x in defects if x["id"]==code)["dictamen"]=="Corrección verificada",code
for d in rows:d[2]+=" Corrección verificada."
pairs0=j(BASE,"trazas/arquitectura.json")["pares_bidireccionales"];pairs1=j(OUT,"trazas/arquitectura.json")["pares_bidireccionales"]
extra=sorted(set(map(tuple,pairs1))-set(map(tuple,pairs0)))
rows.append(["D-02 · Media",f"{len(pairs0)} pares de dominios se importaban mutuamente.",f"{len(pairs1)} pares en la versión probada. Persiste."])
table(["Defecto","Pruebas 1","Pruebas 2"],rows,[32,61,69])
para("El inventario de RNF-001 cuenta importaciones absolutas estáticas entre dominios, incluidas las que están dentro de funciones. Pares añadidos respecto a la ronda anterior: "+", ".join(" y ".join(p) for p in extra)+".")
ocr=csvrows(OUT,"trazas/fidelidad_ocr.csv")
exactos=sum(r["coincidencia"]=="True" for r in ocr)
para(f"Hallazgo adicional de OCR. Solo {exactos} de 24 nombres coincidieron con el texto impreso en su posición al comparar letras y tildes. El conteo y la distribución se corrigieron; la fidelidad de los nombres sigue requiriendo revisión.",True)
para("El nuevo par se localiza en ai_engine/chat.py (importa storage_object de IAM) e iam/account_settings.py (importa embeddings de IA).",True)
heading("Otros fallos en los casos comparables")
if others:
    for r in others:para(r["caso_r2"]+" · "+r["nombre"]+". Consultar la observación y la traza de esa ejecución.",True)
else:para("Ningún otro caso que antes pasaba o que se añadió a la campaña falló.")
para("Las pruebas de integridad verifican el rechazo y el estado posterior. El ensayo de correo comprueba destinatario y contenido en un buzón local. La entrega a través del proveedor externo continúa pendiente.",True)
newpage()
heading("Pantallas y servidor",True)
para("Tiempos de navegación en Chrome y de arranque local de la API. Las cifras centrales son medianas en milisegundos. Un porcentaje negativo indica menor espera en la segunda ronda.")
uiops=[("Pantalla admin_ies","IES · resultados visibles"),("Pantalla egresado","Egresado · primera vacante"),("Chrome 1440 /login","Ingreso · escritorio"),("Arranque hasta catálogo","Arranque hasta 50 vacantes"),("Primera petición al catálogo","Primer HTTP tras abrir puerto")]
table(["Operación","n R1/R2","R1 (ms)","R2 (ms)","Cambio"],[[label,r["r1_n"]+"/"+r["r2_n"],fmt(r["r1_mediana_ms"]),fmt(r["r2_mediana_ms"]),fmt(r["cambio_mediana_pct"],1)+" %"] for op,label in uiops for r in [times[op]]],[61,21,26,26,28])
para("El cronómetro de pantalla termina al aparecer el encabezado de resultados o la primera vacante. Las tres observaciones de arranque por ronda conservan la base local y la caché del sistema operativo. El arranque de referencia procede de la revisión f49dac8.",True)
extra_ui=j(OUT,"trazas/tablero_datos.json")
ok=[v for v in extra_ui if v.get("correcto")]
if ok:para(f"Control adicional del tablero IES: en {len(ok)} de 10 recorridos se verificaron los datos de resultados contra la respuesta de la API. Mediana hasta terminar esa comprobación: {fmt(statistics.median(v['datos_verificados_ms'] for v in ok))} ms. Esta medición se estrenó en Pruebas 2.",True)
else:para("El control adicional del contenido del tablero quedó sin confirmación. Los tiempos históricos comparables corresponden al encabezado visible.",True)
heading("Evidencia de producción")
para("Render confirma el servicio anterior en Oregón y el nuevo en Virginia. En este último, el despliegue activo observado corresponde al commit 2dfc00d. La ejecución funcional local usó 3e5abfa y los cambios presentes en el equipo.")
para("Para ambas regiones se consultaron el conteo HTTP y el P95 de latencia durante la misma franja, de 11:00 a 19:00 en Bogotá, el 30 de noviembre en Oregón y el 1 de diciembre en Virginia. También se consultó el catálogo por ruta y una ventana complementaria alrededor del traslado. Render devolvió series vacías. No hay una cifra de aceleración en producción atribuible al traslado.")
newpage()
heading("API, documentos y carga",True)
para("Percentil 95 de cada ronda en milisegundos, calculado por rango más próximo. Cada celda conserva el orden de las tres rondas. Se excluyen los calentamientos; los errores permanecen en los registros.")
def triple(op,which):
    return " / ".join(fmt(times[f"{op} · ronda {i}"][which+"_p95_ms"],1) for i in (1,2,3))
table(["Operación","Muestras por ronda","R1 · P95 (ms)","R2 · P95 (ms)"],[[label,n,triple(op,"r1"),triple(op,"r2")] for op,label,n in [("catalogo","Catálogo HTTP",100),("modalidad","Filtro de modalidad",100),("recomendaciones","Recomendación HTTP",100),("Tramo vectorial","Consulta vectorial",100),("CV","Extracción de CV",20)]],[43,28,46,45])
para("Catálogo y modalidad alternaron en la carga con 1, 5 y 10 usuarios virtuales. Se usó una pausa de un segundo, 30 segundos de calentamiento y 120 segundos de medición por nivel. Se precargaron vectores sintéticos para medir el tramo vectorial.")
table(["Usuarios","Solicitudes R1/R2","Errores R1/R2","P95 R1/R2 (ms)"],[[str(i),r["r1_n"]+" / "+r["r2_n"],r["r1_errores"]+" / "+r["r2_errores"],fmt(r["r1_p95_ms"],1)+" / "+fmt(r["r2_p95_ms"],1)] for i in (1,5,10) for r in [times[f"Carga {i} usuarios"]]],[27,47,35,53])
heading("Alcance pendiente")
para("Quedan pendientes la validación humana independiente de IA, las sesiones con los autores, la apertura manual de Excel, la entrega real de correo, los navegadores y versiones faltantes y la revisión de accesibilidad completa. Las pruebas simuladas del Copiloto acreditan el comportamiento ante los escenarios programados.")
para("El cruce de 104 cláusulas de 42 requisitos funcionales y 12 no funcionales vincula los casos repetidos con las limitaciones documentadas. La aceptación académica integral sigue pendiente.",True)
newpage()
heading("Evidencia y contraste final",True)
noteimg("flujo_egresado.png","Captura de esta ejecución. Vista de vacantes del egresado con datos sintéticos.")
heading("Qué cambió")
para(f"Pasaron los dos controles críticos de integridad, se recuperaron las 24 entradas del pénsum escaneado y el correo de descarte incluyó la observación del reclutador. En arquitectura, los pares de dominios con importaciones mutuas aumentaron de {len(pairs0)} a {len(pairs1)}.")
for op,label in uiops[:2]:
    r=times[op]; delta=float(r["cambio_mediana_pct"])
    para(f"{label}. La mediana local pasó de {fmt(r['r1_mediana_ms'])} a {fmt(r['r2_mediana_ms'])} ms ({fmt(abs(delta),1)} % {'menos' if delta<0 else 'más'}).",True)
para("En la carpeta Pruebas 2, Comparacion_por_caso.csv permite buscar cada repetición. Reevaluacion_defectos.csv identifica los cinco hallazgos por su ID original y Comparacion_tiempos.csv contiene percentiles, extremos y tamaños de muestra. El subdirectorio ejecuciones conserva las trazas, capturas, planillas y scripts.",True)
def footer(c,document):
    c.setFillColor(colors.HexColor(green));c.rect(0,A4[1]-6*mm,A4[0],6*mm,fill=1,stroke=0)
    c.setFont("Helvetica-Bold",8);c.drawString(21*mm,A4[1]-15*mm,"VÍNCULA   /   ASEGURAMIENTO DE CALIDAD")
    c.setFillColor(colors.HexColor("#516966"));c.setFont("Helvetica",8);c.drawString(21*mm,12*mm,"Pruebas 2   ·   Diciembre 2026");c.drawRightString(188*mm,12*mm,str(c.getPageNumber()))
report=SimpleDocTemplate(str(pdf),pagesize=A4,leftMargin=21*mm,rightMargin=21*mm,topMargin=23*mm,bottomMargin=20*mm,title="Víncula · Pruebas 2",author="Proyecto Víncula")
report.build(story,onFirstPage=footer,onLaterPages=footer)
doc.save(DEST/"Informe_Pruebas_2.docx")
