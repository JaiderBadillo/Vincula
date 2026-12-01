"""
Prueba INTEGRADA del defecto D-05 (RF-024) sobre PostgreSQL local: al descartar, el correo al
candidato lleva la retroalimentación que escribió el reclutador. La entrega a Brevo se sustituye
por un buzón en memoria: nada sale a la red.

    python -m unittest tests_integration.test_correo_descarte -v
"""

from unittest.mock import patch

from tests_integration import localdb

localdb.configure_environment()

from app.core.config import settings  # noqa: E402
from app.integrations import transactional_notifications as mail  # noqa: E402
from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402

RETRO = "Reforzar la documentación de los proyectos presentados."


class CorreoDeDescarte(IntegrationCase):
    async def test_el_correo_lleva_la_retroalimentacion_al_destinatario_correcto(self):
        post = await self.db.fetchval(
            "SELECT p.id FROM postulaciones p JOIN egresados e ON e.id = p.id_egresado "
            "WHERE e.correo_personal = 'personal_a@prueba.example.com' LIMIT 1")
        buzon = []

        async def capturar(destinatario, asunto, texto, html):
            buzon.append(dict(destinatario=destinatario, texto=texto, html=html))
            return True

        async with self.client() as c:
            await self.login(c, "u_reclutador")
            with patch.object(settings, "BREVO_API_KEY", "prueba-local"), patch.object(mail, "_send_with_brevo", new=capturar):
                r = await c.patch(f"/api/v1/reclutador/postulaciones/{post}/mover-fase", json={
                    "fase_nueva": "descartados", "motivo_descarte": "Competencia requerida pendiente", "retroalimentacion": RETRO})
        self.assertEqual(r.status_code, 200, r.text)
        self.assertEqual([m["destinatario"] for m in buzon], ["personal_a@prueba.example.com"])
        self.assertIn(RETRO, buzon[0]["texto"])
        self.assertIn("Reforzar la documentaci", buzon[0]["html"])
        self.assertNotIn("Competencia requerida pendiente", buzon[0]["texto"])  # el motivo interno no se envía
