"""
Pruebas INTEGRADAS de convenios con nombre y varios por pareja empresa-IES (PostgreSQL local, correo simulado).

    python -m unittest tests_integration.test_convenios_varios -v
"""

import unittest
from unittest.mock import AsyncMock, patch

from tests_integration import localdb

localdb.configure_environment()

from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402
from app.modules.convenios import services  # noqa: E402

URL = "/api/v1/convenios"
BENEFICIOS = "Prioridad en la feria de empleo y apoyo en la preselección."


class ConveniosVarios(IntegrationCase):
    async def test_dos_convenios_con_la_misma_ies_y_nombres_distintos(self):
        ies = str(self.ids["ies"])
        body = lambda nombre: {"id_contraparte": ies, "nombre": nombre, "beneficios_empresa": BENEFICIOS, "tipo": "Pasantía"}
        with patch.object(services, "send_vincula_email", AsyncMock(return_value=True)):
            async with self.client() as c:
                await self.login(c, "u_admin_empresa")
                self.assertEqual((await c.post(f"{URL}/propuestas", json={**body("Convenio Sistemas"), "beneficios_empresa": "corto"})).status_code, 422)
                first = await c.post(f"{URL}/propuestas", json=body("Convenio Ingenieros de Sistemas"))
                self.assertEqual(first.status_code, 201, first.text)
                self.assertEqual((await c.post(f"{URL}/propuestas", json=body("Convenio Contaduría"))).status_code, 201)
                self.assertEqual((await c.post(f"{URL}/propuestas", json=body("convenio ingenieros de sistemas"))).status_code, 409)
            async with self.client() as c:
                await self.login(c, "u_admin_ies")
                accepted = await c.post(f"{URL}/propuestas/{first.json()['id']}/responder", json={"accion": "aceptar"})
                self.assertEqual(accepted.status_code, 200, accepted.text)
                mine = (await c.get(f"{URL}/mios")).json()
            agreement = next(a for a in mine["convenios"] if a["nombre"] == "Convenio Ingenieros de Sistemas")
            self.assertEqual(agreement["beneficios_empresa"], BENEFICIOS)
            self.assertIn("Convenio Contaduría", [p["nombre"] for p in mine["propuestas"] if p["estado"] == "pendiente"])
            async with self.client() as c:  # con uno vigente se puede proponer otro distinto, no uno con el mismo nombre
                await self.login(c, "u_admin_empresa")
                self.assertEqual((await c.post(f"{URL}/propuestas", json=body("Convenio Ingenieros de Sistemas"))).status_code, 409)
                self.assertEqual((await c.post(f"{URL}/propuestas", json=body("Convenio Industrial"))).status_code, 201)
                active = (await c.get(f"{URL}/vigentes")).json()
                self.assertEqual([a["nombre"] for a in active], ["Convenio Ingenieros de Sistemas"])


if __name__ == "__main__":
    unittest.main()
