"""Continuación del cálculo de matriz.py, ejecutada en un único proceso."""
from matriz import *
for f in data("trazas/flujos_negocio.json"):
    fail=not f["correcto"]
    defect=({"RF-020 RNF-007":"D-03","RF-026 RNF-007":"D-04"}.get(f["req"], "R2-"+f["req"].split()[0])) if fail else ""
    cid=add(f["familia"],f["req"],f["nombre"],f["esperado"],f["obtenido"],"FALLIDO" if fail else "APROBADO","trazas/flujos_negocio.json","scripts/flujos_negocio.py; reproducir en un clúster nuevo",simulation="PostgreSQL real; firma de URL de CV simulada",stamp=f["fecha"],defect=defect)
    if fail:
        defects.append(dict(id=defect,caso=cid,hallazgo=f["nombre"],impacto=f["obtenido"],reproducir="Ejecutar scripts/flujos_negocio.py y verificar estado persistido",estado="Abierto",evidencia="trazas/flujos_negocio.json"))
sc=data("trazas/puntaje.json")
add("PERF","RF-030","Cálculo ponderado de completitud","Puntajes 0, 20, 0 y 35 en los cuatro perfiles",str([x["obtenido"] for x in sc]),"APROBADO" if all(x["obtenido"]==x["esperado"] for x in sc) else "FALLIDO","trazas/puntaje.json","node scripts/puntaje.mjs","Función de frontend real; sin persistencia")
mail=data("trazas/buzon_local.json")
add("NOT","RF-013","Correo de cambio de fase al egresado","Una plantilla entregada al buzón local del egresado del caso",f"HTTP {mail['estado_http']}; mensajes {len(mail['eventos'])}; destinatario correcto {mail['destino_correcto']}","APROBADO" if mail['estado_http']==200 and len(mail['eventos'])==1 and mail['destino_correcto'] else "FALLIDO","trazas/buzon_local.json","scripts/correo_local.py","Adaptador de entrega Brevo sustituido por buzón en memoria")
ok=mail["texto_en_correo"]
defid="D-05" if not ok else ""
cid=add("POST","RF-024","Retroalimentación escrita al confirmar descarte","El correo contiene la retroalimentación que escribió el reclutador",f"Texto del reclutador presente en la plantilla: {ok}","APROBADO" if ok else "FALLIDO","trazas/buzon_local.json","scripts/correo_local.py; comparar el texto enviado al mover la candidatura con el mensaje capturado","Solo entrega simulada",defect=defid)
if not ok:
    defects.append(dict(id=defid,caso=cid,hallazgo="La plantilla de descarte omite la retroalimentación del reclutador",impacto="El destinatario recibe el aviso general sin el comentario incorporado al cambio de fase",reproducir="Contrastar retroalimentacion_aprobada y texto en buzon_local.json",estado="Abierto",evidencia="trazas/buzon_local.json"))
for x in data("trazas/faq.json"):
    add("ACC","RF-034 RNF-008","Acordeón FAQ de "+x["role"],"Abrir con Enter y cerrar con Espacio la primera pregunta del rol",x.get("pregunta",x.get("etapa","")),"APROBADO" if x["correcto"] else "BLOQUEADO" if x["correcto"] is None else "FALLIDO","trazas/faq.json","scripts/flujo_roles.py --faq; abrir Configuración y Ayuda; operar el control con teclado","Datos de cuentas sintéticas")
extra=[
("MATCH","RF-011","Pertinencia de embeddings en las 100 parejas","Etiquetas previas y salida del proveedor real","BLOQUEADO","referencia_ia/perfiles_vacantes.json","Faltan consenso independiente y destino/presupuesto de inferencia."),
("RAG","RF-037 RF-038 RF-039","Evaluación de 20 respuestas de referencia y entrevistas","Contrastar cada afirmación y turno con sus fuentes","BLOQUEADO","referencia_ia/escenarios_rag.json","Hay fragmentos recuperados. Faltan etiquetas humanas y ejecución con proveedor de prueba."),
("NLP","RF-041 RF-027","Precisión de habilidades y brechas de cinco planes","Contrastar extracciones con anotaciones de los autores","BLOQUEADO","referencia_ia/planes_estudio.json","Faltan etiquetas independientes y consenso."),
("COMP","RNF-009","Versiones pendientes de Firefox, Safari, Chrome y Edge","Ejecutar ambas versiones estables de los cuatro navegadores","BLOQUEADO","trazas/Chrome.json | trazas/Edge.json","Solo se verificó una versión de Chrome y Edge; Chromium adicional."),
("REP","RF-015","Apertura manual de Excel","Abrir y contrastar las hojas y celdas en Excel de escritorio","BLOQUEADO","muestras_excel/trazabilidad.xlsx","Pendiente apertura por un autor y registro de versión."),
("NOT","RF-013","Entrega real al destinatario","Recibir el correo transaccional en un buzón de pruebas y relacionarlo con el evento","BLOQUEADO","logs/backend.json","Falta buzón/proveedor de pruebas confirmado. El backend actual utiliza Brevo por HTTPS."),
("ACC","RNF-008 RF-034","Revisión manual completa de accesibilidad","Completar recorrido de teclado, contraste y revisión de criterios aplicables por pantalla","NO_EJECUTADO","evaluacion_humana/Guia_para_los_autores.md","Se verificó el acordeón con teclado en seis roles. Queda la evaluación completa de los criterios aplicables."),
("SEG","RNF-002","Configuración de transporte del despliegue","Verificar los controles de transporte en un destino de ensayo equivalente","BLOQUEADO","requisitos_fdc125.csv","El protocolo delimita esta campaña al entorno local."),
("DOC","RF-006 RF-007","Rol que aprueba el alta empresarial","Definición institucional coherente de quién puede aprobar","BLOQUEADO","requisitos_fdc125.csv","RF-006 menciona superadministrador y RF-007 administrador IES. Requiere decisión académica."),
("INT","RNF-008","Sesiones internas de interacción de los dos autores","Registrar resultados individuales, tiempo, errores y asistencia","BLOQUEADO","evaluacion_humana/sesiones.csv","Pendientes ambos participantes.")]
for fam_,req,name,expected,status,p,why in extra:
    add(fam_,req,name,expected,why,status,p,"Seguir el plan 01 y el instrumento correspondiente.")
tasks=[("Egresado","Completar perfil y comprobar persistencia"),("Egresado","Cargar CV y abrirlo"),("Egresado","Encontrar vacante y verificar postulación"),("Empresa","Publicar vacante y gestionar candidatura"),("IES","Revisar plan de estudios y consultar brecha"),("Egresado","Consultar al Copiloto y cerrar entrevista")]
csvw("evaluacion_humana/sesiones.csv",[dict(autor=a,observador=b,tarea=i,rol=role,consigna=t,limite_acordado_s="",inicio="",fin="",duracion_s="",desenlace="",errores="",ayudas="",observaciones="") for a,b in [(1,2),(2,1)] for i,(role,t) in enumerate(tasks,1)])
# Preservar todas las cláusulas de origen incluso si solo existe una prueba relacionada.
# El registro de revisión documental se aparta de los estados de las ejecuciones técnicas.
den=[]
for code,r in requirements.items():
    parts=[part.strip(" .") for part in re.split(r";\s*|\.\s+(?=[A-ZÁÉÍÓÚ])",r["criterio"]) if part.strip(" .")]
    linked=[c["caso_id"] for c in catalog if code in c["requisito_ids"].split()]
    for i,part in enumerate(parts,1):
        den.append(dict(requisito=code,clausula=f"{code}.{i:02}",pagina=r["pagina_inicio"],criterio=part,casos_relacionados_para_revision=" ".join(linked),
            estado_academico="PENDIENTE DE COTEJO" if linked else "BRECHA EXPLÍCITA",accion="Revisar las aserciones enlazadas y señalar qué parte acredita cada una." if linked else "Diseñar y ejecutar un caso específico para este criterio."))
    if not linked:
        add(fam(code),code,r["titulo"],r["criterio"],"No hay aserción directamente asignada en esta corrida.","NO_EJECUTADO","requisitos_fdc125.csv","Preparar escenario específico desde la HU "+r["historias"]+" y verificar cada cláusula en el entorno de ensayo.")
csvw("catalogo_casos.csv",catalog);csvw("ejecuciones.csv",runs);csvw("trazabilidad.csv",trace);csvw("clausulas_fdc125.csv",den);csvw("mediciones.csv",samples);csvw("defectos.csv",defects)
states=collections.Counter(r["estado"] for r in runs)
metrics=dict(estados=dict(states),casos=len(runs),suites=summ,series=roll,defectos=defects,requisitos=len(requirements),clausulas=len(den),mediciones=len(samples),referencias_sin_asociacion_previa=sorted(set(r["requisito"] for r in den if r["estado_academico"]=="BRECHA EXPLÍCITA")),metodo_percentil="Rango más próximo: posición ceil(0.95*n) ascendente. Latencias de éxitos; errores conservados en trazas y tasa separada.",tasa_aprobacion_casos=states["APROBADO"]/(states["APROBADO"]+states["FALLIDO"]),avance=(states["APROBADO"]+states["FALLIDO"])/len(runs),cumplimiento_integral="NO_DETERMINABLE")
dump("resumen_metricas.json",metrics)
print(json.dumps(states))


