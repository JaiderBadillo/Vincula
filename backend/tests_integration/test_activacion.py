"""
Pruebas INTEGRADAS de RF-001 sobre PostgreSQL local. Simulado: el envío del correo (se captura el enlace).

    python -m unittest tests_integration.test_activacion -v
"""

import unittest
from unittest.mock import AsyncMock, patch

from tests_integration import localdb

localdb.configure_environment()

from tests_integration.test_privacidad_sesiones_auditoria import API, IntegrationCase  # noqa: E402  (carga app.main)
from app.integrations.transactional_notifications import build_message  # noqa: E402
from app.modules.iam import activation, password_reset  # noqa: E402

PASSWORD = "Clave-sintetica-123*"


class Activacion(IntegrationCase):
    async def asyncSetUp(self):
        await super().asyncSetUp()
        activation._last_sent.clear()
        self.mail = AsyncMock(return_value=True)
        patcher = patch.object(activation, "send_vincula_email", self.mail)
        patcher.start()
        self.addCleanup(patcher.stop)

    async def register(self, client, email):
        row = await self.db.fetchrow("SELECT id_institucion, nombre FROM programas_academicos LIMIT 1")
        return await client.post(f"{API}/registro-egresado", json={
            "tipo_documento": "CC", "numero_documento": "900000001", "nombre_completo": "Persona Sintetica",
            "correo": email, "password": PASSWORD, "telefono": "3000000000", "departamento": "Santander",
            "ciudad": "Bucaramanga", "id_institucion": str(row["id_institucion"]), "carrera": row["nombre"],
            "ano_graduacion": "2025", "autoriza_datos": True})

    async def state(self, email):
        return await self.db.fetchval("SELECT estado::text FROM usuarios WHERE correo_electronico = $1", email)

    def link_token(self):
        url = self.mail.await_args.kwargs["activar_url"]
        self.assertIn(url, build_message("registro_egresado", {"activar_url": url})[1])
        return url.split("#token=")[1]

    async def test_documento_repetido_responde_con_motivo_y_no_500(self):
        async with self.client() as c:
            self.assertEqual((await self.register(c, "primera@prueba.example.com")).status_code, 200)
            res = await self.register(c, "segunda@prueba.example.com")  # mismo documento, otro correo
        self.assertEqual(res.status_code, 400, res.text)
        self.assertIn("Ya existe una cuenta con el documento", res.json()["detail"])
        self.assertIsNone(await self.state("segunda@prueba.example.com"))

    async def test_no_entra_hasta_activar_y_el_enlace_no_es_una_sesion(self):
        email = "nueva@prueba.example.com"
        login = {"correo": email, "password": PASSWORD}
        async with self.client() as c:
            res = await self.register(c, email)
            self.assertEqual(res.status_code, 200, res.text)
            self.assertEqual(await self.state(email), "pendiente_verificacion")
            token = self.link_token()
            self.assertEqual((await c.post(f"{API}/login", json=login)).status_code, 403)
            self.assertEqual(self.mail.await_count, 1)  # no se reenvía antes de un minuto
            self.assertEqual((await c.post(f"{API}/login", json={**login, "password": "otra-clave-999"})).status_code, 401)
            self.assertEqual((await c.get("/api/v1/egresados/perfil", headers={"Authorization": f"Bearer {token}"})).status_code, 401)
            self.assertEqual((await c.post(f"{API}/activar", json={"token": token[:-3] + "xyz"})).status_code, 400)
            for _ in range(2):
                self.assertEqual((await c.post(f"{API}/activar", json={"token": token})).status_code, 200)
            self.assertEqual((await c.post(f"{API}/login", json=login)).status_code, 200)
            await self.db.execute("UPDATE usuarios SET estado = 'suspendido' WHERE correo_electronico = $1", email)
            self.assertEqual((await c.post(f"{API}/activar", json={"token": token})).status_code, 400)
            self.assertEqual(await self.state(email), "suspendido")

    async def test_recuperar_la_contrasena_tambien_activa(self):
        email = "ocupado@prueba.example.com"
        codes = []

        async def deliver(_recipient, code):
            codes.append(code)
            return True

        with patch.object(password_reset, "_email_configured", lambda: True), patch.object(password_reset, "_deliver_code", deliver), \
             patch.object(password_reset, "send_vincula_email", AsyncMock()):
            async with self.client() as c:
                await self.register(c, email)
                await c.post(f"{API}/recuperar-contrasena/solicitar", json={"correo": email})
                res = await c.post(f"{API}/recuperar-contrasena/confirmar",
                                   json={"correo": email, "codigo": codes[0], "nueva_contrasena": "Nueva-clave-456*"})
                self.assertEqual(res.status_code, 200, res.text)
                self.assertEqual(await self.state(email), "activo")


if __name__ == "__main__":
    unittest.main()
