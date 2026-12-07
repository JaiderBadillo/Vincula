import contextlib
import datetime as dt
import json
import logging
import re
import subprocess
import sys
import tempfile
import time
import unittest
from entorno import OUT, ROOT, BACK, aislar, cluster

grupo = sys.argv[1]
aislar()
dest = OUT / "logs"
if (dest / (grupo + ".json")).exists():
    raise SystemExit("Conservar este registro. Usar otra carpeta de ejecución.")
logging.disable(logging.CRITICAL)
filas = []
def hora():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")

class Resultado(unittest.TestResult):
    def startTest(self, caso):
        super().startTest(caso)
        self.inicio = time.perf_counter()
        self.hora = hora()

    def registrar(self, caso, estado, detalle=""):
        filas.append(dict(nombre=caso.id(), fecha=self.hora, estado=estado, detalle=detalle,
                          ms=round((time.perf_counter()-self.inicio)*1000, 2)))

    def addSuccess(self, caso):
        super().addSuccess(caso)
        self.registrar(caso, "APROBADO")

    def addSkip(self, caso, reason):
        super().addSkip(caso, reason)
        self.registrar(caso, "NO_EJECUTADO", reason)

    def error(self, caso, err, estado):
        import traceback
        location = traceback.extract_tb(err[2])[-1]
        detalle = f"{err[0].__name__} en {location.name} L{location.lineno}"
        if err[0] is AssertionError:
            msg = str(err[1])
            if len(msg) <= 140 and not re.search(r"token|secret|password|cookie|https?://|@", msg, re.I):
                detalle += ": " + msg
        self.registrar(caso, estado, detalle)

    def addError(self, caso, err):
        super().addError(caso, err)
        self.error(caso, err, "BLOQUEADO")

    def addFailure(self, caso, err):
        super().addFailure(caso, err)
        self.error(caso, err, "FALLIDO")

if grupo in ("backend", "integracion"):
    db = cluster() if grupo == "integracion" else contextlib.nullcontext()
    with db:
        if grupo == "integracion":
            from tests_integration import localdb
            localdb.configure_environment()
        import app.main
        folder = "tests_integration" if grupo == "integracion" else "tests"
        suite = unittest.defaultTestLoader.discover(str(BACK/folder), top_level_dir=str(BACK) if grupo=="integracion" else None)
        resultado = Resultado()
        suite.run(resultado)
        rc = int(not resultado.wasSuccessful())
elif grupo == "frontend":
    import os
    os.environ["EXCEL_SAMPLE_DIR"] = str(OUT / "muestras_excel")
    for f in sorted((ROOT/"frontend/tests").glob("*.test.mjs")):
        stamp=hora()
        proc=subprocess.run(["node","--test","--test-reporter=tap",str(f)],capture_output=True,encoding="utf-8",errors="replace")
        (dest/(f.stem+".tap")).write_text(proc.stdout,encoding="utf-8")
        for m in re.finditer(r"^(ok|not ok) \d+ - (.+)$",proc.stdout,re.M):
            label=m[2].strip()
            status="NO_EJECUTADO" if "# SKIP" in label or "# TODO" in label else ("APROBADO" if m[1]=="ok" else "FALLIDO")
            filas.append(dict(nombre=f.name+" / "+label,fecha=stamp,estado=status,detalle="",ms=None))
    rc=int(any(r["estado"]=="FALLIDO" for r in filas))
else:
    raise SystemExit("Grupo desconocido")
(dest/(grupo+".json")).write_text(json.dumps({"comando":"python scripts/suites.py "+grupo,"salida":rc,"casos":filas},ensure_ascii=False,indent=2),encoding="utf-8")
from collections import Counter
print(grupo, dict(Counter(r["estado"] for r in filas)))
sys.exit(rc)

