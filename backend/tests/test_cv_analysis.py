"""RF-005: la hoja de vida solo aporta lo que dice literalmente."""

import unittest

from app.core.skill_extraction import extract_cv_data


class AnalisisHojaDeVida(unittest.TestCase):
    def test_habilidades_idiomas_y_enlaces_con_evidencia(self):
        data = extract_cv_data("Experiencia con Python y trabajo en equipo.\nIdiomas: Inglés nivel B2, francés.\n"
                               "www.linkedin.com/in/ana-prueba | github.com/anaprueba")
        self.assertIn("Python", [s["nombre"] for s in data["tecnicas"]])
        self.assertIn("Trabajo en equipo", [s["nombre"] for s in data["blandas"]])
        self.assertNotIn("GitHub", [s["nombre"] for s in data["tecnicas"]])  # solo aparece dentro del enlace
        self.assertTrue(all(s["evidencia"] for s in data["tecnicas"] + data["blandas"]))
        self.assertEqual(data["idiomas"], [{"nombre": "Inglés", "nivel": "B2"}])  # sin nivel escrito no se inventa
        self.assertEqual(data["enlaces"], {"linkedin": "linkedin.com/in/ana-prueba", "github": "github.com/anaprueba"})

    def test_texto_sin_datos_reconocibles(self):
        data = extract_cv_data("Persona responsable que busca su primera oportunidad.")
        self.assertEqual((data["idiomas"], data["enlaces"], data["tecnicas"]), ([], {}, []))


if __name__ == "__main__":
    unittest.main()
