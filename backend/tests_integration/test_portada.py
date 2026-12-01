"""
Pruebas INTEGRADAS de la foto de fondo de la vacante sobre PostgreSQL local.

    python -m unittest tests_integration.test_portada -v
"""

import base64
import unittest

from tests_integration import localdb

localdb.configure_environment()

from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402

PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")
COVER = "data:image/png;base64," + base64.b64encode(PNG).decode()


class Portada(IntegrationCase):
    async def test_subir_ver_y_quitar_la_foto(self):
        vacancy = str(await self.db.fetchval("SELECT id FROM vacantes WHERE estado = 'abierta' LIMIT 1"))
        async with self.client() as c:
            self.assertEqual((await c.get(f"/api/v1/vacantes/{vacancy}/portada")).status_code, 404)
            await self.login(c, "u_admin_empresa")
            self.assertEqual((await c.put(f"/api/v1/vacantes/{vacancy}", json={"portada": "data:text/html;base64,PHA+"})).status_code, 422)
            saved = await c.put(f"/api/v1/vacantes/{vacancy}", json={"portada": COVER})
            self.assertEqual(saved.status_code, 200, saved.text)
            self.assertTrue(saved.json()["portada_version"])
        async with self.client() as c:  # pública: las etiquetas <img> no envían token
            image = await c.get(f"/api/v1/vacantes/{vacancy}/portada?v={saved.json()['portada_version']}")
            self.assertEqual((image.status_code, image.headers["content-type"], image.content), (200, "image/png", PNG))
            catalog = (await c.get("/api/v1/vacantes", params={"limit": 50})).json()["items"]
            row = next(v for v in catalog if v["id"] == vacancy)
            self.assertTrue(row["portada_version"])
            self.assertNotIn("base64", str(catalog))  # el listado no lleva la imagen
        async with self.client() as c:  # recomendaciones del egresado
            await self.login(c, "u_egresado_a")
            recommended = (await c.get("/api/v1/ia/vacantes-recomendadas", params={"limit": 50})).json()["vacantes"]
            self.assertTrue(next(v for v in recommended if v["id"] == vacancy)["portada_version"])
        async with self.client() as c:
            await self.login(c, "u_admin_empresa")
            removed = await c.put(f"/api/v1/vacantes/{vacancy}", json={"portada": None})
            self.assertIsNone(removed.json()["portada_version"])
            self.assertEqual((await c.get(f"/api/v1/vacantes/{vacancy}/portada")).status_code, 404)


if __name__ == "__main__":
    unittest.main()
