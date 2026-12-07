import asyncio
import functools
import http.server
import os
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import threading
import time
from entorno import OUT,ROOT,aislar,cluster,puerto
from navegador import Static
import uvicorn
aislar()
with cluster(),tempfile.TemporaryDirectory(prefix="vincula_roles_") as tmp:
    from tests_integration import servir_local
    from app.core.config import settings
    from tests_integration.fixtures import PASSWORD
    target=Path(tmp)/"build"
    site=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Static,directory=str(target)))
    front=f"http://127.0.0.1:{site.server_port}"
    ap=puerto()
    api=f"http://127.0.0.1:{ap}"
    settings.CORS_ORIGINS=[front]
    from fastapi.middleware.cors import CORSMiddleware
    for m in servir_local.app.user_middleware:
        if m.cls is CORSMiddleware:
            m.kwargs["allow_origins"]=[front]
    random.seed(212)
    ids=asyncio.run(servir_local.seed(100))
    serv=uvicorn.Server(uvicorn.Config(servir_local.app,host="127.0.0.1",port=ap,log_level="critical",access_log=False))
    thread=threading.Thread(target=serv.run,daemon=True);thread.start()
    threading.Thread(target=site.serve_forever,daemon=True).start()
    try:
        while not serv.started:
            time.sleep(.1)
        subprocess.run(["node","node_modules/vite/bin/vite.js","build","--outDir",str(target)],cwd=ROOT/"frontend",env={**os.environ,"VITE_API_BASE_URL":api+"/api/v1"},check=True,stdout=subprocess.DEVNULL)
        pkgs=Path(os.environ["LOCALAPPDATA"])/"ms-playwright/.links"
        mod=next(Path(f.read_text().strip()) for f in pkgs.iterdir() if Path(f.read_text().strip()).joinpath("package.json").is_file())
        script="faq.cjs" if "--faq" in sys.argv else "flujo_roles.cjs"
        subprocess.run(["node",str(OUT/"scripts"/script),str(mod),front,api,str(ids["programa"]),str(OUT)],
                       env={**os.environ,"QA_CLAVE_SINTETICA":PASSWORD},check=True)
    finally:
        site.shutdown();serv.should_exit=True;thread.join(12)

