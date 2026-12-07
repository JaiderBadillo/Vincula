import csv
import re
import pymupdf
from entorno import OUT, ROOT

doc = pymupdf.open(next((ROOT/"Pruebas").glob("*125*.pdf")))
rows = []
def cell(page, box):
    if not box:
        return ""
    x0,y0,x1,y1 = box
    words = [w[4] for w in page.get_text("words") if x0 <= (w[0]+w[2])/2 < x1 and y0 <= (w[1]+w[3])/2 < y1]
    return " ".join(words).replace("\u200b","").strip()

for n in range(68,83):
    page=doc[n-1]
    for table in page.find_tables().tables:
        first=cell(page,table.rows[0].cells[0])
        if first not in ("ID RF","ID RNF"):
            continue
        for row in table.rows[1:]:
            vals=[cell(page,box) for box in row.cells]
            raw=vals[0].replace(" ","")
            if re.fullmatch(r"R(?:N)?F-\d{3}", raw):
                rows.append([raw,n,*vals[1:]])
            elif not raw and rows:
                for i,val in enumerate(vals[1:],2):
                    if val:
                        rows[-1][i]+=" "+val

clean=[]
# La última página funcional contiene dos tablas parciales sin una cabecera completa.
last = doc[76].get_text()
assert "RF-042" in last and "huérfanas" in last and "anotaciones" in last
assert rows[40][0] == "RF-041"
rows[40][5] += " evidencia; contrastar extracción y clasificación con anotaciones revisadas."
rows.insert(41, ["RF-042",77,"Administración de estructura académica",
    "Registrar y actualizar sedes, facultades, programas y asesores de cada institución para mantener la pertenencia académica y los permisos del seguimiento.",
    "Alta","Validar campos y relaciones jerárquicas; evitar duplicados de códigos dentro del ámbito definido; impedir modificación desde otra IES y eliminación que deje referencias huérfanas; conservar historial de cambios críticos.","HU-59"])
for v in rows:
    if len(v)==7:
        code,p,title,desc,prio,crit,hu=v
    else:
        code,p,title,clase,desc,crit=v
        prio=hu=""
    clean.append([code,p,title,desc,crit,prio,hu])
with (OUT/"requisitos_fdc125.csv").open("w",newline="",encoding="utf-8-sig") as f:
    wr=csv.writer(f);wr.writerow(["requisito","pagina_inicio","titulo","descripcion","criterio","prioridad","historias"]);wr.writerows(clean)
print(len(clean),[r[0] for r in clean])

