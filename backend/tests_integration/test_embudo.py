"""
Pruebas INTEGRADAS de RF-019 / HU-22 sobre PostgreSQL local.

    python -m unittest tests_integration.test_embudo -v
"""

import unittest
import uuid

from tests_integration import localdb

localdb.configure_environment()

from tests_integration.test_privacidad_sesiones_auditoria import CONFIG, IntegrationCase  # noqa: E402

FUNNEL = "/api/v1/empresas/embudo-vacantes"


class Embudo(IntegrationCase):
    async def test_alcance_visitas_y_conversion_sin_identificar_a_nadie(self):
        vacancy = await self.db.fetchval("SELECT id_vacante FROM postulaciones LIMIT 1")
        for who, times in (("u_egresado_a", 2), ("u_egresado_c", 1)):
            async with self.client() as c:
                await self.login(c, who)
                for _ in range(times):
                    self.assertEqual((await c.post(f"/api/v1/vacantes/{vacancy}/visita")).status_code, 204)
                self.assertEqual((await c.post(f"/api/v1/vacantes/{uuid.uuid4()}/visita")).status_code, 404)
                self.assertEqual((await c.get(FUNNEL)).status_code, 403)
                self.assertIn("Vacante visitada", (await c.get(f"{CONFIG}/mis-datos")).text)
        applied = await self.db.fetchval(
            """SELECT count(*) FROM postulaciones p JOIN visitas_vacante s USING (id_egresado, id_vacante)
               WHERE p.id_vacante = $1""", vacancy)
        for who in ("u_admin_empresa", "u_reclutador"):
            async with self.client() as c:
                await self.login(c, who)
                self.assertEqual((await c.post(f"/api/v1/vacantes/{vacancy}/visita")).status_code, 403)
                res = await c.get(FUNNEL)
                row = next(r for r in res.json() if r["id"] == str(vacancy))
                self.assertEqual((row["alcance"], row["visitas"], row["conversion"]), (2, 3, applied * 50.0))
                self.assertNotIn("egresado", res.text.lower())


if __name__ == "__main__":
    unittest.main()
