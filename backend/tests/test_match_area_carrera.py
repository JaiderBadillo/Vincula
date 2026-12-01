# -*- coding: utf-8 -*-
"""La afinidad académica premia la misma área de la carrera y castiga un área distinta conocida."""
import unittest
import uuid
from types import SimpleNamespace

from app.modules.ai_engine.services import TalentMatcherService as Matcher


def egresado(programa):
    return SimpleNamespace(competencias=[], academicos=[
        SimpleNamespace(sello_digital=None, id_programa=uuid.uuid4(), programa=SimpleNamespace(nombre=programa))])


def vacante(titulo, categoria):
    return SimpleNamespace(competencias=[], requisitos=[], programas_afines=[],
                           titulo=titulo, descripcion="", categoria=categoria)


BACKEND = vacante("Desarrollador Backend Junior", "Tecnología y datos")
PRODUCCION = vacante("Supervisor de Producción Junior", "Producción y operaciones")


class TestAreaDeLaCarrera(unittest.TestCase):
    def test_industrial_ve_primero_produccion_que_software(self):
        industrial = egresado("Ingeniería Industrial")
        prod = Matcher.calculate_match(industrial, PRODUCCION)
        soft = Matcher.calculate_match(industrial, BACKEND)
        self.assertTrue(prod.afinidad_academica)
        self.assertFalse(soft.afinidad_academica)
        self.assertGreater(prod.match_score - soft.match_score, 10)

    def test_sistemas_ve_primero_software(self):
        sistemas = egresado("Ingeniería de Sistemas")
        self.assertGreater(Matcher.calculate_match(sistemas, BACKEND).match_score,
                           Matcher.calculate_match(sistemas, PRODUCCION).match_score)

    def test_carrera_sin_area_reconocida_no_se_castiga(self):
        derecho = egresado("Derecho")
        self.assertEqual(Matcher.calculate_match(derecho, BACKEND).match_score,
                         Matcher.calculate_match(derecho, PRODUCCION).match_score)


if __name__ == "__main__":
    unittest.main()
