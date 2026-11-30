# -*- coding: utf-8 -*-
"""Quien elige «A ninguna» no entrega su correo ni su teléfono a las empresas. Sin base de datos real."""

import unittest

import app.modules.iam  # noqa: F401  primero: evita un import circular de los modelos
from app.modules.vacancies_ats.candidate_profile import comparte_contacto


class ContactPrivacyTests(unittest.TestCase):
    def test_only_the_none_option_hides_contact(self):
        self.assertFalse(comparte_contacto({"privacy": {"showContact": "none"}}))
        for compartido in (None, {}, {"privacy": {}}, {"privacy": {"showContact": "applications"}},
                           {"privacy": {"showContact": "all"}}, {"privacy": "texto"}):
            self.assertTrue(comparte_contacto(compartido), compartido)


if __name__ == "__main__":
    unittest.main()
