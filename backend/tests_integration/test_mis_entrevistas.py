"""
Pruebas INTEGRADAS de "Mis entrevistas" (PostgreSQL local, correo simulado).

    python -m unittest tests_integration.test_mis_entrevistas -v
"""

import unittest
from datetime import date, timedelta
from unittest.mock import AsyncMock, patch

from tests_integration import localdb

localdb.configure_environment()

from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402
from app.modules.vacancies_ats import services  # noqa: E402

DAY = date.today() + timedelta(days=3)
RANGE = {"desde": date.today().isoformat(), "hasta": (date.today() + timedelta(days=40)).isoformat()}


class MisEntrevistas(IntegrationCase):
    async def test_calendario_y_nota_compartida_solo_para_las_partes(self):
        row = await self.db.fetchrow("""SELECT p.id, u.correo_electronico FROM postulaciones p
            JOIN egresados g ON g.id = p.id_egresado JOIN usuarios u ON u.id = g.id_usuario LIMIT 1""")
        owner = row["correo_electronico"].split("@")[0]
        with patch.object(services, "send_vincula_email", AsyncMock(return_value=True)):
            async with self.client() as c:
                await self.login(c, "u_admin_empresa")
                created = await c.post(f"/api/v1/reclutador/postulaciones/{row['id']}/entrevistas", json={
                    "fecha_entrevista": DAY.isoformat(), "franja_horaria": "10:00 AM - 11:00 AM", "modalidad": "Virtual",
                    "objetivo": "Entrevista técnica"})
                self.assertEqual(created.status_code, 201, created.text)
                company = (await c.get("/api/v1/entrevistas/mias", params=RANGE)).json()
        self.assertEqual(len(company), 1)
        interview = company[0]
        self.assertTrue(interview["candidato"])
        async with self.client() as c:
            await self.login(c, owner)
            mine = (await c.get("/api/v1/entrevistas/mias", params=RANGE)).json()
            self.assertEqual([i["id"] for i in mine], [interview["id"]])
            self.assertIsNone(mine[0]["candidato"])  # el egresado no necesita verse a sí mismo
            saved = await c.put(f"/api/v1/entrevistas/{interview['id']}/nota", json={"nota": "Me conecto por https://zoom.us/j/123"})
            self.assertEqual((saved.status_code, saved.json()["nota_autor"]), (200, "egresado"))
        other = "u_egresado_b" if owner != "u_egresado_b" else "u_egresado_a"
        async with self.client() as c:
            await self.login(c, other)
            self.assertEqual((await c.get("/api/v1/entrevistas/mias", params=RANGE)).json(), [])
            self.assertEqual((await c.put(f"/api/v1/entrevistas/{interview['id']}/nota", json={"nota": "x"})).status_code, 404)
        async with self.client() as c:
            await self.login(c, "u_admin_empresa")
            seen = (await c.get("/api/v1/entrevistas/mias", params=RANGE)).json()[0]
            self.assertEqual(seen["nota"], "Me conecto por https://zoom.us/j/123")
            cleared = await c.put(f"/api/v1/entrevistas/{interview['id']}/nota", json={"nota": "  "})
            self.assertIsNone(cleared.json()["nota"])
            self.assertEqual((await c.get("/api/v1/entrevistas/mias", params={**RANGE, "hasta": "2030-01-01"})).status_code, 422)


if __name__ == "__main__":
    unittest.main()
