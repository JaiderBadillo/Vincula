# -*- coding: utf-8 -*-
"""Lectura por secciones de la hoja de vida: experiencia y habilidades tal como están escritas (texto sintético)."""
import unittest

from app.core.cv_sections import parse_range, read_sections
from app.core.skill_extraction import extract_cv_data

CV = """ANA PÉREZ RUIZ
SOBRE MÍ
Tecnóloga en logística con experiencia en bodega.
EXPERIENCIA LABORAL
Auxiliar de Bodega | Distribuidora Andina (Bucaramanga)
(Febrero 2023 – Actualidad)
• Recepción y verificación de mercancía.
• Control de inventarios con Excel.
Cajera — Supermercado El Sol
2021 - 2022
• Arqueo de caja.
Cargo: Mesera
Junio - agosto 2020
FORMACIÓN ACADÉMICA
Tecnología en Logística — SENA (2022)
HABILIDADES Y COMPETENCIAS
Herramientas digitales
Excel, Word, digitación
rápida y correo electrónico.
• Habilidades personales: puntualidad, servicio al cliente y trabajo bajo presión.
REFERENCIAS
Luis Gómez – Jefe de bodega ( Celular: 3000000000 )
"""


class RangosDeFechas(unittest.TestCase):
    def test_formatos(self):
        casos = {
            "(Diciembre 2024 – Septiembre de 2026)": ("2024-12", "2026-09", False, False),
            "06/2024 - Actualidad": ("2024-06", None, True, False),
            "2021 - 2023": ("2021-01", "2023-12", False, True),
            "Junio - agosto 2021": ("2021-06", "2021-08", False, False),
            "Noviembre - enero 2021-2022": ("2021-11", "2022-01", False, False),
            "Ene. 2020 a Mar. 2021": ("2020-01", "2021-03", False, False),
            "Marzo de 2019 hasta la fecha": ("2019-03", None, True, False),
        }
        for texto, (inicio, fin, actual, aprox) in casos.items():
            r = parse_range(texto)
            self.assertEqual((r["inicio"], r["fin"], r["actual"], r["aproximada"]), (inicio, fin, actual, aprox), texto)

    def test_lo_que_no_es_rango(self):
        for texto in ("C.C 1096065488", "Técnico (2023)", "Mercaimpulsador | Masterchef", "[Mes, 2024] – [Mes, Año]", "2026 - 2021"):
            self.assertIsNone(parse_range(texto), texto)


class Secciones(unittest.TestCase):
    def test_experiencia(self):
        exp = read_sections(CV)["experiencia"]
        self.assertEqual([(e["cargo"], e["empresa"], e["inicio"], e["fin"], e["actual"]) for e in exp], [
            ("Auxiliar de Bodega", "Distribuidora Andina (Bucaramanga)", "2023-02", None, True),
            ("Cajera", "Supermercado El Sol", "2021-01", "2022-12", False),
            ("Mesera", "", "2020-06", "2020-08", False),
        ])
        self.assertIn("Control de inventarios con Excel.", exp[0]["descripcion"])
        self.assertTrue(exp[1]["aproximada"])

    def test_habilidades_listadas_y_referencias_fuera(self):
        data = extract_cv_data(CV)
        tecnicas = [s["nombre"] for s in data["tecnicas"]]
        blandas = [s["nombre"] for s in data["blandas"]]
        for nombre in ("Excel", "Word", "Digitación rápida", "Correo electrónico"):
            self.assertIn(nombre, tecnicas)
        for nombre in ("Puntualidad", "Orientación al cliente", "Trabajo bajo presión"):
            self.assertIn(nombre, blandas)
        self.assertNotIn("Servicio al cliente", blandas)  # es la misma «Orientación al cliente»
        self.assertFalse(any("3000000000" in e["evidencia"] for e in data["experiencia"]))
        self.assertEqual(len(data["experiencia"]), 3)

    def test_sin_secciones_no_adivina(self):
        self.assertEqual(read_sections("Texto suelto sin títulos. 2020 - 2021 Cargo: Algo")["experiencia"], [])


if __name__ == "__main__":
    unittest.main()
