import asyncio
import datetime as dt
import json
import logging
from entorno import OUT,aislar,cluster
aislar()
logging.disable(logging.CRITICAL)
import httpx

async def ejecutar():
    from tests_integration import localdb
    localdb.configure_environment()
    from app.main import app
    from app.core import database
    from app.core.security import get_password_hash,verify_password
    from tests_integration import fixtures
    from unittest.mock import AsyncMock,patch
    from app.integrations.supabase_storage import SupabaseStorageService
    storage=patch.object(SupabaseStorageService,"create_signed_url",new=AsyncMock(return_value="https://storage.example.test/cv-sintetico.pdf"))
    storage.start()
    localdb.recreate()
    database.init_engine()
    ids=await fixtures.seed()
    db=await fixtures.owner()
    rows=[]
    def record(req,fam,n,expected,actual,passed):
        rows.append(dict(req=req,familia=fam,nombre=n,esperado=expected,obtenido=actual,correcto=bool(passed),fecha=dt.datetime.now().astimezone().isoformat()))
    async def auth(c,who):
        res=await c.post("/api/v1/auth/login",json={"correo":who+"@prueba.example.com","password":fixtures.PASSWORD})
        res.raise_for_status()
        c.headers["authorization"]="Bearer "+res.json()["access_token"]
    def client():
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url="https://local.test")
    hash_=get_password_hash("muestra sintética")
    factor=int(hash_.split("$")[2])
    record("RNF-003","AUT","Costo de bcrypt y comprobación de credenciales","Costo mínimo 8 y coincidencia solo con el texto original",f"Factor {factor}",factor>=8 and verify_password("muestra sintética",hash_) and not verify_password("otro",hash_))
    url="/api/v1/egresados/perfil";vid=ids["vacante"]
    async with client() as c:
        await auth(c,"u_egresado_c")
        async def extra(value):
            response=await c.patch(url,json={"perfil_adicional":value})
            after=(await c.get(url)).json().get("perfil_adicional",{})
            return response.status_code,after
        cert={"id":"CURSO-QA","type":"course","title":"Curso sintético de SQL","institution":"IES de prueba"}
        status,after=await extra({"otherEducation":[cert]})
        record("RF-021","PERF","Guardar formación complementaria y leerla en una nueva solicitud","HTTP 200 y registro recuperable",f"HTTP {status}; coincidencia {after.get('otherEducation')==[cert]}",status==200 and after.get("otherEducation")==[cert])
        exp=dict(type="work",company="Empresa de ensayo",role="Analista",start="2025-06",end="2025-01",current=False,description="Registro sintético")
        status,after=await extra({"experience":[exp]})
        persisted=after.get("experience")==[exp]
        record("RF-020 RNF-007","PERF","Experiencia con fecha de fin anterior al inicio","Rechazar el intervalo y conservar el estado anterior",f"HTTP {status}; intervalo persistido: {persisted}",status in (400,422) and not persisted)
        own=await c.get(url);previous=own.json().get("institucion_nombre")
        await c.patch(url,json={"institucion_nombre":"Institución de ensayo no oficial"})
        new=(await c.get(url)).json().get("institucion_nombre")
        record("RF-033","PERF","Origen de la institución del historial académico","El nombre oficial se conserva al actualizar datos editables",f"Nombre de origen conservado: {previous==new and bool(previous)}",previous==new and bool(previous))
        target=f"/api/v1/postulaciones/{vid}"
        a=await c.post(target,json={});b=await c.post(target,json={})
        count=await db.fetchval("SELECT count(*) FROM postulaciones WHERE id_egresado=$1 AND id_vacante=$2",ids["egr_c"],vid)
        record("RF-010","POST","Postular dos veces a la misma vacante","Una postulación persistida y segunda petición rechazada",f"HTTP {a.status_code}/{b.status_code}; filas {count}",a.status_code==201 and b.status_code in (400,409,422) and count==1)
        hist=await c.get("/api/v1/egresados/mis-postulaciones")
        history=hist.json()
        record("RF-018","POST","La nueva postulación aparece en el historial del egresado","Leer exactamente una entrada del titular",f"HTTP {hist.status_code}; entradas {len(history)}",hist.status_code==200 and isinstance(history,list) and len(history)==1)
    async with client() as c:
        await auth(c,"u_admin_empresa")
        before=await db.fetchval("SELECT salario_minimo FROM vacantes WHERE id=$1",vid)
        res=await c.put(f"/api/v1/vacantes/{vid}",json={"salario_minimo":-1})
        after=await db.fetchval("SELECT salario_minimo FROM vacantes WHERE id=$1",vid)
        record("RF-026 RNF-007","VAC","Salario mínimo negativo en edición de vacante","Rechazar monto negativo y preservar el salario",f"HTTP {res.status_code}; salario conservado: {before==after}",res.status_code in (400,422) and before==after)
    async with client() as c:
        await auth(c,"u_reclutador")
        res=await c.patch(f"/api/v1/reclutador/postulaciones/{ids['post_a']}/mover-fase",json={"fase_nueva":"entrevista"})
        board=await c.get(f"/api/v1/reclutador/kanban/{vid}")
        fase=await db.fetchval("SELECT fase_actual::text FROM postulaciones WHERE id=$1",ids["post_a"])
        record("RF-032","POST","Cambio de fase y lectura posterior del tablero","Fase entrevista persistida y candidato identificable en el tablero",f"HTTP {res.status_code}/{board.status_code}; fase {fase}",res.status_code==200 and board.status_code==200 and fase=="entrevista" and str(ids["post_a"]) in board.text)
    await db.close()
    storage.stop()
    await database.engine.dispose()
    (OUT/"trazas/flujos_negocio.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf-8")

with cluster():
    asyncio.run(ejecutar())

