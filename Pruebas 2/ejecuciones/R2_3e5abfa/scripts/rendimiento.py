import asyncio
import datetime as dt
import json
import logging
import random
import threading
import time
from entorno import OUT, aislar, cluster, puerto
aislar()
logging.disable(logging.CRITICAL)
import httpx
import uvicorn

async def ensayo(port):
    from tests_integration import servir_local
    random.seed(212)
    await servir_local.seed(100)
    api=uvicorn.Server(uvicorn.Config(servir_local.app,host="127.0.0.1",port=port,log_level="critical",access_log=False))
    thread=threading.Thread(target=api.run,daemon=True)
    thread.start()
    rows=[]
    backend=f"http://127.0.0.1:{port}"
    from tests_integration import fixtures
    from app.modules.ai_engine import embeddings
    from app.core.config import settings
    from tests_integration.medir_latencias import random_vectors,blocked
    settings.EMBEDDINGS_ENABLED=True
    settings.GEMINI_API_KEY="local"
    embeddings.embed=random_vectors
    try:
        while not api.started:
            await asyncio.sleep(.05)
        async with httpx.AsyncClient(base_url=backend,trust_env=False,timeout=30) as c:
            login=await c.post("/api/v1/auth/login",json={"correo":"u_egresado_a@prueba.example.com","password":fixtures.PASSWORD})
            auth={"Authorization":"Bearer "+login.json()["access_token"]}
            url="/api/v1/ia/vacantes-recomendadas"
            warm=await c.get(url,params={"limit":50},headers=auth)
            warm.raise_for_status()
            embeddings.embed=blocked
            async def one(op,ronda,vu,calentar,fase):
                started=dt.datetime.now(dt.timezone.utc).isoformat()
                start=time.perf_counter()
                status=err=vector=None
                try:
                    params={"limit":50}
                    if op=="modalidad":
                        params["modalidad"]="Remoto"
                    rec=op=="recomendaciones"
                    r=await c.get(url if rec else "/api/v1/vacantes",params=params,headers=auth if rec else {})
                    elapsed=(time.perf_counter()-start)*1000
                    status=r.status_code
                    r.raise_for_status()
                    vals=r.json()["vacantes" if rec else "items"]
                    assert vals and len(vals)<=50
                    if op=="modalidad":
                        assert all(v["modalidad"].lower()=="remoto" for v in vals)
                    if rec:
                        import re
                        m=re.search(r"vectorial;dur=([\d.]+)",r.headers.get("server-timing",""))
                        vector=float(m[1]) if m else None
                except Exception as exc:
                    elapsed=(time.perf_counter()-start)*1000
                    err=type(exc).__name__
                rows.append(dict(inicio_utc=started,ms=round(elapsed,3),vector_ms=vector,operacion=op,ronda=ronda,
                                 concurrencia=vu,calentamiento=calentar,fase=fase,estado_http=status,error=err))
                return err
            for r in range(1,4):
                for op in ("catalogo","modalidad","recomendaciones"):
                    for i in range(105):
                        await one(op,r,1,i<5,"serie")
            for vu in (1,5,10):
                for warming,duration in ((True,30),(False,120)):
                    end=time.perf_counter()+duration
                    async def worker(i):
                        consecutive=0
                        while time.perf_counter()<end:
                            error=await one(("catalogo","modalidad")[i%2],1,vu,warming,"carga")
                            consecutive=consecutive+1 if error else 0
                            if consecutive>=3:
                                raise RuntimeError("Indisponibilidad sostenida")
                            i+=1
                            await asyncio.sleep(1)
                    await asyncio.gather(*(worker(i) for i in range(vu)))
    finally:
        api.should_exit=True
        thread.join(12)
        (OUT/"trazas"/"http.json").write_text(json.dumps(rows,ensure_ascii=False),encoding="utf-8")

with cluster():
    asyncio.run(ensayo(puerto()))

