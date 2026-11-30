"""
Pruebas INTEGRADAS de RF-022 / HU-61 sobre PostgreSQL local. Simulado: el envío del correo.

    python -m unittest tests_integration.test_vencimientos -v
"""

import unittest
import uuid
from datetime import date, timedelta
from unittest.mock import AsyncMock, patch

from tests_integration import localdb

localdb.configure_environment()

from tests_integration import fixtures  # noqa: E402
from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402  (carga app.main)
from app.core import database  # noqa: E402
from app.integrations.transactional_notifications import build_message  # noqa: E402
from app.modules.convenios import services  # noqa: E402

TODAY = date(2026, 11, 29)


class Vencimientos(IntegrationCase):
    async def agreement(self, code, days, estado="activo"):
        return await fixtures.insert(self.db, "convenios_interinstitucionales", id=uuid.uuid4(), id_empresa=self.ids["empresa"],
                                     id_institucion=self.ids["ies"], codigo_convenio=code, modalidad="Laboral",
                                     fecha_inicio=TODAY - timedelta(days=365), fecha_vencimiento=TODAY + timedelta(days=days),
                                     estado=estado)

    async def run_check(self, mail, today=TODAY):
        with patch.object(services, "send_vincula_email", mail):
            async with database.AsyncSessionLocal() as session:
                return await services.avisar_vencimientos(session, today)

    async def alerts(self):
        rows = await self.db.fetch("SELECT tipo, mensaje FROM notificaciones WHERE tipo LIKE 'convenio_%'")
        return [(r["tipo"], r["mensaje"].split()[2]) for r in rows]

    async def test_avisa_a_las_dos_partes_una_sola_vez(self):
        for code, days, estado in (("PRONTO", 30, "activo"), ("PASADO", -1, "activo"), ("LEJOS", 31, "activo"),
                                   ("VIEJO", -31, "activo"), ("CERRADO", 5, "terminado")):
            await self.agreement(code, days, estado)
        mail = AsyncMock(return_value=True)
        self.assertEqual(await self.run_check(mail), 4)  # dos convenios, dos partes
        first = await self.alerts()
        self.assertEqual({code for _, code in first}, {"PRONTO", "PASADO"})
        for call in mail.await_args_list:
            self.assertIn("PRONTO" if call.args[0] == "convenio_por_vencer" else "PASADO",
                          build_message(call.args[0], call.kwargs)[1])
        self.assertEqual(await self.run_check(mail), 0)
        self.assertEqual((mail.await_count, await self.alerts()), (4, first))
        # cuando el que estaba por vencer vence, se avisa de nuevo una vez
        self.assertEqual(await self.run_check(mail, TODAY + timedelta(days=31)), 4)  # PRONTO venció y LEJOS entra en plazo


if __name__ == "__main__":
    unittest.main()
