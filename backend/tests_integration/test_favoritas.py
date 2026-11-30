"""
Pruebas INTEGRADAS de RF-031 / HU-55 sobre PostgreSQL local: lista privada, persistente y sin postulación.

    python -m unittest tests_integration.test_favoritas -v
"""

import unittest
import uuid

from tests_integration import localdb

localdb.configure_environment()

from tests_integration.test_privacidad_sesiones_auditoria import CONFIG, IntegrationCase  # noqa: E402

URL = "/api/v1/egresados/favoritas"


class Favoritas(IntegrationCase):
    async def test_privada_persistente_y_sin_postulacion(self):
        vacancy = str(await self.db.fetchval("SELECT id FROM vacantes WHERE estado = 'abierta' LIMIT 1"))
        before = await self.db.fetchval("SELECT count(*) FROM postulaciones")
        async with self.client() as c:
            self.assertEqual((await c.get(URL)).status_code, 401)
            await self.login(c, "u_egresado_a")
            for _ in range(2):  # repetir no duplica
                self.assertEqual((await c.put(f"{URL}/{vacancy}")).status_code, 204)
            self.assertEqual((await c.put(f"{URL}/{uuid.uuid4()}")).status_code, 404)
            mine = await c.get(f"{CONFIG}/mis-datos")
            self.assertIn("Vacante favorita", mine.text)
        async with self.client() as c:  # otra cuenta no las ve ni las borra
            await self.login(c, "u_egresado_b")
            self.assertEqual((await c.get(URL)).json(), [])
            await c.delete(f"{URL}/{vacancy}")
        async with self.client() as c:
            await self.login(c, "u_reclutador")
            self.assertEqual((await c.get(URL)).status_code, 403)
        async with self.client() as c:  # nueva sesión: siguen ahí
            await self.login(c, "u_egresado_a")
            self.assertEqual([v["id"] for v in (await c.get(URL)).json()], [vacancy])
            self.assertEqual((await c.delete(f"{URL}/{vacancy}")).status_code, 204)
            self.assertEqual((await c.get(URL)).json(), [])
        self.assertEqual(await self.db.fetchval("SELECT count(*) FROM postulaciones"), before)


if __name__ == "__main__":
    unittest.main()
