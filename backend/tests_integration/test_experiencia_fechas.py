"""
Prueba INTEGRADA del defecto D-03 (RF-020) sobre PostgreSQL local: una experiencia cuyo fin es
anterior al inicio se rechaza y el perfil guardado queda como estaba.

    python -m unittest tests_integration.test_experiencia_fechas -v
"""

from unittest.mock import AsyncMock, patch

from tests_integration import localdb

localdb.configure_environment()

from app.integrations.supabase_storage import SupabaseStorageService  # noqa: E402
from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402

URL = "/api/v1/egresados/perfil"
VALIDA = dict(type="work", company="Empresa de ensayo", role="Auxiliar", start="2024-02", end="2024-11", current=False)
INVERTIDA = dict(type="work", company="Empresa de ensayo", role="Analista", start="2025-06", end="2025-01",
                 current=False, description="Registro sintético")  # los mismos datos de la hoja de pruebas


# Leer el perfil firma el enlace de la hoja de vida: en local no hay Storage
@patch.object(SupabaseStorageService, "create_signed_url", new=AsyncMock(return_value="https://storage.example.test/cv.pdf"))
class ExperienciaConFechas(IntegrationCase):
    async def test_fin_anterior_al_inicio_se_rechaza_y_no_se_guarda(self):
        async with self.client() as c:
            await self.login(c, "u_egresado_c")
            self.assertEqual((await c.patch(URL, json={"perfil_adicional": {"experience": [VALIDA]}})).status_code, 200)

            r = await c.patch(URL, json={"perfil_adicional": {"experience": [VALIDA, INVERTIDA]}})
            self.assertEqual(r.status_code, 422, r.text)
            self.assertIn("termina antes de empezar", r.text)

        async with self.client() as c:  # otra sesión lee lo que quedó en la base
            await self.login(c, "u_egresado_c")
            guardado = (await c.get(URL)).json()["perfil_adicional"].get("experience")
        self.assertEqual(guardado, [VALIDA])
