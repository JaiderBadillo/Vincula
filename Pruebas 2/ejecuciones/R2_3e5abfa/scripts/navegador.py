"""Revisión automatizada de rutas públicas con navegadores locales y perfil temporal."""
import asyncio
import base64
import functools
import http.server
import json
import os
from pathlib import Path
import subprocess
import tempfile
import threading
import time
import urllib.request
import websockets
from entorno import ROOT, OUT, puerto

class Static(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if "." not in self.path.rsplit("/",1)[-1]:
            self.path="/index.html"
        super().do_GET()
    def log_message(self,*args):
        pass

async def revisar(ws, url, marca, version):
    seq=0
    rows=[]
    async def call(method,params=None):
        nonlocal seq
        seq+=1
        msg_id=seq
        await ws.send(json.dumps(dict(id=msg_id,method=method,params=params or {})))
        while True:
            msg=json.loads(await asyncio.wait_for(ws.recv(),10))
            if msg.get("id")==msg_id:
                if "error" in msg:
                    raise RuntimeError(str(msg["error"]))
                return msg.get("result",{})
    async def expr(js):
        out=await call("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True})
        return out.get("result",{}).get("value")
    await call("Page.enable")
    await call("Network.enable")
    await call("Network.setBlockedURLs",{"urls":["https://*","http://localhost:8000/*"]})
    for width in (320,768,1440):
        await call("Emulation.setDeviceMetricsOverride",dict(width=width,height=900,deviceScaleFactor=1,mobile=False))
        for path in ("/login","/registro-egresado"):
            for i in range(1,11 if path=="/login" else 2):
                await call("Page.navigate",{"url":"about:blank"})
                await call("Page.navigate",{"url":url+path})
                result=None
                for _ in range(70):
                    try:
                        result=await expr("""(async()=>{if(!document.querySelector('form input') || !document.querySelector('h1,h2')) return null;await new Promise(requestAnimationFrame);return {ms:performance.now(),ancho:document.documentElement.clientWidth,documento:document.documentElement.scrollWidth,titulo:document.querySelector('h1,h2').innerText,campos:document.querySelectorAll('form input').length};})()""")
                    except RuntimeError:
                        pass
                    if result:
                        break
                    await asyncio.sleep(.025)
                row=dict(navegador=marca,version=version,ruta=path,ancho=width,repeticion=i,resultado=result)
                if result and i==1:
                    await call("Input.dispatchKeyEvent",{"type":"keyDown","key":"Tab","windowsVirtualKeyCode":9})
                    await call("Input.dispatchKeyEvent",{"type":"keyUp","key":"Tab","windowsVirtualKeyCode":9})
                    row["primer_foco"]=await expr("document.activeElement.tagName")
                    names=await call("Accessibility.getFullAXTree")
                    row["controles_sin_nombre"]=[n.get("role",{}).get("value") for n in names["nodes"] if not n.get("ignored") and n.get("role",{}).get("value") in {"textbox","button","combobox","checkbox"} and not n.get("name",{}).get("value")]
                    shot=await call("Page.captureScreenshot",{"format":"png"})
                    name=marca+"_"+path[1:]+"_"+str(width)+".png"
                    (OUT/"capturas"/name).write_bytes(base64.b64decode(shot["data"]))
                    row["captura"]="capturas/"+name
                rows.append(row)
    return rows

def main():
    with tempfile.TemporaryDirectory(prefix="vincula_web_") as tmp:
        folder=Path(tmp)
        dist=folder/"build"
        env={**os.environ,"VITE_API_BASE_URL":"http://localhost:8000/api/v1"}
        build=subprocess.run(["node","node_modules/vite/bin/vite.js","build","--outDir",str(dist)],cwd=ROOT/"frontend",env=env,capture_output=True)
        (OUT/"logs"/"compilacion.txt").write_bytes(build.stdout+build.stderr)
        build.check_returncode()
        server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Static,directory=str(dist)))
        threading.Thread(target=server.serve_forever,daemon=True).start()
        shell=next((Path(os.environ["LOCALAPPDATA"])/"ms-playwright").glob("chromium_headless_shell-*/*/*headless-shell.exe"))
        for marca,exe in (("Chromium",str(shell)),("Chrome",r"C:\Program Files\Google\Chrome\Application\chrome.exe"),("Edge",r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")):
            port=puerto()
            proc=subprocess.Popen([exe,"--headless=new","--disable-background-networking","--no-first-run","--disable-component-update","--disable-sync","--disable-gpu",
                                   "--user-data-dir="+str(folder/marca),"--remote-debugging-port="+str(port),"about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            try:
                base=f"http://127.0.0.1:{port}"
                for _ in range(100):
                    try:
                        tabs=json.load(urllib.request.urlopen(base+"/json/list",timeout=.5))
                        break
                    except OSError:
                        if proc.poll() is not None:
                            raise RuntimeError("El navegador terminó antes de abrir la pestaña")
                        time.sleep(.1)
                page=next(p for p in tabs if p["type"]=="page")
                version=json.load(urllib.request.urlopen(base+"/json/version"))["Browser"]
                async def run():
                    async with websockets.connect(page["webSocketDebuggerUrl"],proxy=None,compression=None,max_size=30_000_000) as ws:
                        return await revisar(ws,f"http://127.0.0.1:{server.server_port}",marca,version)
                rows=asyncio.run(run())
                (OUT/"trazas"/(marca+".json")).write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf-8")
            except Exception as exc:
                import traceback
                (OUT/"logs"/(marca+"_incidencia_3.txt")).write_text(traceback.format_exc(),encoding="utf-8")
            finally:
                if proc.poll() is None:
                    subprocess.run(["taskkill","/PID",str(proc.pid),"/T","/F"],capture_output=True)
                    proc.wait(timeout=15)
        server.shutdown()
if __name__=="__main__":
    main()

