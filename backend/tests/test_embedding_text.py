"""El texto que se vectoriza incluye la experiencia con la misma clave que guarda el perfil."""

import unittest
from types import SimpleNamespace

from app.modules.ai_engine.embeddings import profile_text


class ProfileTextTest(unittest.TestCase):
    def test_incluye_experiencia_y_omite_datos_personales(self):
        graduate = SimpleNamespace(
            titular_profesional="Tecnóloga en sistemas", biografia="", academicos=[], nombre_completo="Ana Prueba",
            perfil_adicional={"experience": [{"type": "work", "role": "Auxiliar de soporte", "company": "Empresa X",
                                              "description": "Atendí incidentes de red"}]})
        text = profile_text(graduate, ["Python"])
        self.assertIn("Auxiliar de soporte", text)
        self.assertIn("Atendí incidentes de red", text)
        self.assertNotIn("Ana Prueba", text)

    def test_sin_experiencia_no_falla(self):
        graduate = SimpleNamespace(titular_profesional="", biografia="", academicos=[], perfil_adicional={"experience": None})
        self.assertEqual(profile_text(graduate, ["Excel"]), "Excel")


if __name__ == "__main__":
    unittest.main()
