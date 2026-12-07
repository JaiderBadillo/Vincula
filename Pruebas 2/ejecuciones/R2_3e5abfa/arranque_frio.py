"""Tres arranques de proceso con la misma base sintética. Ejecutar con python -B."""
import asyncio
import datetime as dt
import json
import os
from pathlib import Path
import random
import socket
import subprocess
import sys
import time
import urllib.request

OUT=Path(__file__).resolve().parent
ARCHIVO=OUT
sys.path.insert(0,str(ARCHIVO/"scripts"))
from entorno import ROOT, aislar, cluster, puerto

def servir(port):
    aislar()
    from tests_integration import localdb
    localdb.configure_environment()
    import uvicorn
    uvicorn.run("app.main:app",host="127.0.0.1",port=port,access_log=False,log_level="critical")

def medir():
    aislar()
    dest=OUT/"arranque_frio.json"
    if dest.exists():
        raise FileExistsError("Conservar la primera serie y usar otra carpeta para repetir.")
    filas=[]
    from urllib.error import HTTPError
    with cluster():
        from tests_integration import servir_local
        random.seed(212)
        asyncio.run(servir_local.seed(100))
        for r in range(1,4):
            port=puerto()
            row=dict(ronda=r,inicio=dt.datetime.now().astimezone().isoformat(),calentamientos=0)
            inicio=time.perf_counter()
            child=subprocess.Popen([sys.executable,"-B",str(Path(__file__).resolve()),"servir",str(port)],
                                   stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            try:
                while True:
                    if child.poll() is not None or time.perf_counter()-inicio>60:
                        raise RuntimeError("El proceso no alcanzó la escucha local")
                    with socket.socket() as conn:
                        if conn.connect_ex(("127.0.0.1",port))==0:
                            break
                    time.sleep(.02)
                ini_http=time.perf_counter()
                opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
                with opener.open(f"http://127.0.0.1:{port}/api/v1/vacantes?limit=50",timeout=30) as response:
                    raw=response.read()
                    fin=time.perf_counter()
                    body=json.loads(raw)
                    row.update(estado_http=response.status,items=len(body["items"]),total=body["total"],
                               correcto=response.status==200 and len(body["items"])==50 and body["total"]==100,
                               proceso_a_respuesta_ms=round((fin-inicio)*1000,2),
                               primera_peticion_http_ms=round((fin-ini_http)*1000,2))
            except Exception as ex:
                row.update(correcto=False,error=type(ex).__name__,duracion_hasta_error_ms=round((time.perf_counter()-inicio)*1000,2))
            finally:
                child.terminate();child.wait(timeout=10);filas.append(row)
    version=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    dest.write_text(json.dumps(dict(commit=version,condicion="Reinicio del proceso API; PostgreSQL y caché del sistema operativo compartidos entre rondas. Primer GET de catálogo, sin calentamiento HTTP.",muestras=filas),ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(filas))
if __name__=="__main__":
    if sys.argv[1:2]==["servir"]:
        servir(int(sys.argv[2]))
    else:
        medir()


