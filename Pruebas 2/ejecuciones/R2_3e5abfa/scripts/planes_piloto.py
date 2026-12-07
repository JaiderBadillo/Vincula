from entorno import OUT
import json
programas=[
    ("Tecnología en desarrollo de software",[("Programación I",["Python","Git"]),("Bases de datos",["SQL","PostgreSQL"]),("Desarrollo web",["JavaScript","React"])]),
    ("Tecnología en gestión contable",[("Contabilidad básica",["Contabilidad"]),("Sistemas contables",["Excel","Facturación"]),("Análisis de costos",["Costos","Presupuestos"])]),
    ("Tecnología en logística",[("Almacenamiento",["Inventarios"]),("Planificación operativa",["Logística","Excel"]),("Distribución",["Transporte"])]),
    ("Tecnología en redes",[("Fundamentos de redes",["Redes"]),("Sistemas operativos",["Linux"]),("Enrutamiento",["Cisco"])]),
    ("Ingeniería industrial",[("Estadística aplicada",["Minitab"]),("Gestión de calidad",["ISO 9001","Control de Calidad"]),("Diseño de procesos",["AutoCAD"])])]
planes=[dict(id=f"PL{i}",programa=n,version="piloto-1",asignaturas=[dict(codigo=f"PL{i}-{j}01",semestre=j,nombre=subject,competencias_declaradas=skills) for j,(subject,skills) in enumerate(courses,1)]) for i,(n,courses) in enumerate(programas,1)]
(OUT/"referencia_ia/planes_estudio.json").write_text(json.dumps(planes,ensure_ascii=False,indent=2),encoding="utf-8")

