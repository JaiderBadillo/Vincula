import functools
import http.server
import os
from pathlib import Path
import subprocess
import tempfile
import threading
from navegador import Static
from entorno import ROOT,OUT
with tempfile.TemporaryDirectory(prefix="vincula_ui_") as tmp:
    target=Path(tmp)/"dist"
    subprocess.run(["node","node_modules/vite/bin/vite.js","build","--outDir",str(target)],
                   cwd=ROOT/"frontend",env={**os.environ,"VITE_API_BASE_URL":"http://localhost:8000/api/v1"},check=True,stdout=subprocess.DEVNULL)
    server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Static,directory=str(target)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        packages=Path(os.environ["LOCALAPPDATA"])/"ms-playwright/.links"
        module=next(Path(f.read_text().strip()) for f in packages.iterdir() if Path(f.read_text().strip()).joinpath("package.json").is_file())
        subprocess.run(["node",str(OUT/"scripts/medir_ui.cjs"),str(module),f"http://127.0.0.1:{server.server_port}",str(OUT)],check=True)
    finally:
        server.shutdown()

