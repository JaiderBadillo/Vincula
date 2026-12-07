import ast
import csv
import datetime as dt
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
from collections import defaultdict
from pathlib import Path
import psutil
from entorno import ROOT,OUT,BACK,BIN
def git(*args):
    return subprocess.check_output(["git","-c","core.quotepath=false",*args],cwd=ROOT).decode("utf-8",errors="replace").strip()
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(name,data):
    (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
sources=[]
for folder,ext in [(BACK/"app","*.py"),(BACK/"tests","*.py"),(BACK/"tests_integration","*.py"),(ROOT/"frontend/src","*"),(ROOT/"frontend/tests","*.mjs"),(ROOT/"database","*.sql")]:
    for f in folder.rglob(ext):
        if f.is_file() and f.suffix.lower() in {".py",".js",".jsx",".ts",".css",".json",".sql",".mjs"}:
            sources.append(f)
sources+=list((ROOT/"Pruebas").glob("*.pdf"))+list((ROOT/"Pruebas").glob("*.md"))+[ROOT/"frontend/package.json",ROOT/"frontend/package-lock.json",BACK/"requirements.txt"]
with (OUT/"fuentes_sha256.csv").open("w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f);w.writerow(["ruta_relativa","sha256"]);w.writerows((p.relative_to(ROOT).as_posix(),sha(p)) for p in sorted(sources) if p.exists())
dump("ambiente.json",dict(fecha=dt.datetime.now().astimezone().isoformat(),commit=git("rev-parse","HEAD"),rama=git("branch","--show-current"),archivos_modificados=git("diff","--name-status").splitlines(),sistema=platform.platform(),cpu=platform.processor(),procesadores_logicos=os.cpu_count(),ram_gib=round(psutil.virtual_memory().total/2**30,2),python=platform.python_version(),node=subprocess.check_output(["node","--version"]).decode().strip(),postgres=subprocess.check_output([str(BIN/"postgres.exe"),"--version"]).decode().strip(),dependencias={n:importlib.metadata.version(n) for n in ("fastapi","uvicorn","asyncpg","sqlalchemy","pydantic","httpx","pypdf","rapidocr","onnxruntime","reportlab","pymupdf")},inventario_scripts_backend=[p.name for p in (BACK/"scripts").glob("*.py")],exclusion="Scripts administrativos de limpieza, semillas, producción y pruebas sin aislamiento. Suites autorizadas bajo scripts/suites.py. No se archivaron configuraciones privadas."))
modules={p.name for p in (BACK/"app/modules").iterdir() if (p/"router.py").is_file()}
edges=defaultdict(set)
for folder in sorted(modules):
    for f in (BACK/"app/modules"/folder).glob("*.py"):
        for n in ast.walk(ast.parse(f.read_text(encoding="utf-8-sig"))):
            names=[n.module or ""] if isinstance(n,ast.ImportFrom) else [t.name for t in n.names] if isinstance(n,ast.Import) else []
            for name in names:
                p=name.split(".")
                if len(p)>=3 and p[:2]==["app","modules"] and p[2] in modules and p[2]!=folder:
                    edges[folder].add(p[2])
mutual=sorted([sorted([a,b]) for a in edges for b in edges[a] if a<b and a in edges.get(b,set())])
dump("trazas/arquitectura.json",dict(dominios=sorted(modules),dependencias_explicitas={a:sorted(v) for a,v in edges.items()},pares_bidireccionales=mutual,alcance="Importaciones absolutas entre dominios, incluso dentro de funciones. Un enlace bidireccional entre dominios no implica fallo de importación al iniciar la aplicación."))

