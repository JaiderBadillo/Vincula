"""
Prueba INTEGRADA del defecto D-04 (RF-026) sobre PostgreSQL local: editar una vacante con salario
negativo se rechaza y el salario guardado no cambia; el salario queda siempre como una sola cifra.

    python -m unittest tests_integration.test_salario_vacante -v
"""

from tests_integration import localdb

localdb.configure_environment()

from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402


class SalarioDeVacante(IntegrationCase):
    async def salario(self, vid):
        return await self.db.fetchrow("SELECT salario_minimo, salario_maximo FROM vacantes WHERE id = $1", vid)

    async def test_monto_negativo_o_rango_invertido_se_rechaza_y_se_conserva(self):
        vid = await self.db.fetchval("SELECT id FROM vacantes WHERE estado = 'abierta' LIMIT 1")
        async with self.client() as c:
            await self.login(c, "u_admin_empresa")
            ok = await c.put(f"/api/v1/vacantes/{vid}", json={"salario_minimo": 2_500_000, "salario_maximo": 2_500_000})
            self.assertEqual(ok.status_code, 200, ok.text)
            antes = await self.salario(vid)

            for cambio in ({"salario_minimo": -1}, {"salario_maximo": -5}):
                r = await c.put(f"/api/v1/vacantes/{vid}", json=cambio)
                self.assertEqual(r.status_code, 422, (cambio, r.text))
                self.assertEqual(await self.salario(vid), antes, cambio)

            # Una sola cifra: aunque se envíe un rango, mínimo y máximo quedan iguales
            r = await c.put(f"/api/v1/vacantes/{vid}", json={"salario_minimo": 2_800_000, "salario_maximo": 3_500_000})
            self.assertEqual(r.status_code, 200, r.text)
            self.assertEqual(tuple(await self.salario(vid)), (2_800_000, 2_800_000))
