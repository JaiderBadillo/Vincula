import asyncio
import json
import logging
from unittest.mock import patch
from entorno import OUT,aislar,cluster
aislar();logging.disable(logging.CRITICAL)
import httpx
async def main():
    from tests_integration import localdb
    localdb.configure_environment()
    from app.main import app
    from app.core import database
    from app.core.config import settings
    from tests_integration import fixtures
    from app.integrations import transactional_notifications as mail
    localdb.recreate();database.init_engine();ids=await fixtures.seed()
    inbox=[]
    feedback="Reforzar la documentación de los proyectos presentados."
    async def capture(recipient,subject,plain,html):
        inbox.append(dict(destinatario=recipient,asunto=subject,texto=plain))
        return True
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url="https://local.test") as c:
        r=await c.post("/api/v1/auth/login",json={"correo":"u_reclutador@prueba.example.com","password":fixtures.PASSWORD});r.raise_for_status()
        c.headers["authorization"]="Bearer "+r.json()["access_token"]
        with patch.object(settings,"BREVO_API_KEY","prueba-local"),patch.object(mail,"_send_with_brevo",new=capture):
            res=await c.patch(f"/api/v1/reclutador/postulaciones/{ids['post_a']}/mover-fase",json={"fase_nueva":"descartados","motivo_descarte":"Competencia requerida pendiente","retroalimentacion":feedback})
        result=dict(estado_http=res.status_code,eventos=inbox,retroalimentacion_aprobada=feedback,entrega_en_red=False,
                    destino_correcto=any(x["destinatario"]=="personal_a@prueba.example.com" for x in inbox),texto_en_correo=any(feedback in x["texto"] for x in inbox))
    (OUT/"trazas/buzon_local.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    await database.engine.dispose()
with cluster():
    asyncio.run(main())

