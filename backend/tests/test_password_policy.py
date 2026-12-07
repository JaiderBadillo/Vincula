"""Estándar único de contraseña al crear o cambiar una; el inicio de sesión no lo exige."""
import unittest

from pydantic import ValidationError

from app.core.password_policy import password_problem
from app.modules.iam.advisor_settings import PasswordChange
from app.modules.iam.schemas import LoginRequest, RegisterGraduateRequest

BASE = dict(numero_documento="1", nombre_completo="Ana Prueba", correo="ana@example.com",
            departamento="Santander", ciudad="Bucaramanga", carrera="X", ano_graduacion="2025")


class PasswordPolicyTest(unittest.TestCase):
    def test_rule(self):
        self.assertIsNone(password_problem("Vincula-2026"))
        self.assertIn("al menos 8", password_problem("Ab1*"))
        self.assertIn("letra", password_problem("12345678*"))
        self.assertIn("número", password_problem("Contraseña*"))
        self.assertIn("símbolo", password_problem("Contrasena123"))
        self.assertIn("72", password_problem("A1*" + "x" * 70))

    def test_registration_has_no_default_password_and_rejects_weak_ones(self):
        with self.assertRaises(ValidationError):
            RegisterGraduateRequest(**BASE)  # antes quedaba con «Egresado123*»
        with self.assertRaises(ValidationError) as error:
            RegisterGraduateRequest(**BASE, password="sinnumeros!")
        self.assertIn("número", str(error.exception))
        self.assertEqual(RegisterGraduateRequest(**BASE, password="Vincula-2026").password, "Vincula-2026")

    def test_change_requires_it_but_login_does_not(self):
        with self.assertRaises(ValidationError):
            PasswordChange(contrasena_actual="vieja", nueva_contrasena="corta1!")
        self.assertEqual(LoginRequest(correo="ana@example.com", password="antigua").password, "antigua")


if __name__ == "__main__":
    unittest.main()
