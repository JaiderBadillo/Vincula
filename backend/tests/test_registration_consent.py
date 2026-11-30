"""Sin autorización expresa de datos no se crea la cuenta (Ley 1581)."""

import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from app.modules.iam.schemas import RegisterGraduateRequest
from app.modules.iam.services import IAMService


class ConsentTest(unittest.IsolatedAsyncioTestCase):
    async def test_la_autorizacion_no_viene_dada_y_sin_ella_no_se_toca_la_base(self):
        self.assertFalse(RegisterGraduateRequest.model_fields["autoriza_datos"].default)
        session = SimpleNamespace(execute=AsyncMock())
        with self.assertRaisesRegex(ValueError, "autorizar"):
            await IAMService.register_graduate(session, SimpleNamespace(autoriza_datos=False))
        session.execute.assert_not_awaited()


if __name__ == "__main__":
    unittest.main()
