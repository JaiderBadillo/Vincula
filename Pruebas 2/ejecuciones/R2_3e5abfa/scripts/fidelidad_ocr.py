"""Compara los nombres devueltos por OCR con el texto impreso en la imagen."""
import ast
import unicodedata
from contraste import OUT, ROOT, j, save
from pathlib import Path
fixture=ROOT/"backend/tests_integration/medir_documentos.py"
tree=ast.parse(fixture.read_text(encoding="utf-8-sig"))
subjects=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="SUBJECTS" for t in n.targets))
def normalize(s):
    return " ".join(unicodedata.normalize("NFC",s).casefold().split())
semesters={s["semester_number"]:s["subjects"] for s in j(OUT,"trazas/pensum_ocr.json")["resultado"]["semesters"]}
rows=[]
for sem in range(4):
    got=semesters.get(sem+1,[])
    for i in range(6):
        expected=subjects[(sem+i)%8][:22]
        actual=got[i]["name"] if i<len(got) else ""
        rows.append(dict(semestre=sem+1,posicion=i+1,impreso=expected,reconocido=actual,coincidencia=normalize(expected)==normalize(actual)))
save(OUT/"trazas/fidelidad_ocr.csv",rows)
print(sum(x["coincidencia"] for x in rows),"/",len(rows))
