"""Cada error responde con un motivo concreto: dato repetido, relación inexistente, validación o referencia."""
import unittest

from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from sqlalchemy.exc import IntegrityError

from app.core import errors


def pg_error(sqlstate, constraint=None, detail="", column=None):
    cause = type("PgError", (Exception,), {})()
    cause.sqlstate, cause.constraint_name, cause.detail, cause.column_name = sqlstate, constraint, detail, column
    orig = Exception("db")
    orig.__cause__ = cause
    return IntegrityError("INSERT ...", {}, orig)


class Datos(BaseModel):
    password: str = Field(min_length=8)


app = FastAPI()
errors.register(app)


@app.get("/choque/{caso}")
def choque(caso: str):
    raise {
        "correo": pg_error("23505", "usuarios_correo_electronico_key"),
        "cedula": pg_error("23505", "egresados_numero_documento_key"),
        "otro": pg_error("23505", "x_key", 'Key (telefono)=(300) already exists.'),
        "relacion": pg_error("23503", "fk", 'Key (id_sede)=(abc) is not present in table "sedes".'),
        "en_uso": pg_error("23503", "fk", 'Key (id)=(1) is still referenced from table "postulaciones".'),
        "falta": pg_error("23502", column="numero_documento"),
    }[caso]


@app.get("/validacion")
def validacion():
    Datos(password="corta")


@app.get("/aviso")
def aviso():
    raise ValueError("El correo ana@x.com ya se encuentra registrado.")


@app.get("/fallo")
def fallo():
    raise RuntimeError("detalle interno que no debe verse")


class ErrorHandlersTest(unittest.TestCase):
    def setUp(self):
        self.c = TestClient(app, raise_server_exceptions=False)

    def detail(self, path, status):
        r = self.c.get(path)
        self.assertEqual(r.status_code, status, r.text)
        return r.json()["detail"]

    def test_repeated_data_says_which_field(self):
        self.assertIn("correo ya está registrado", self.detail("/choque/correo", 409))
        self.assertIn("número de documento (cédula)", self.detail("/choque/cedula", 409))
        self.assertEqual(self.detail("/choque/otro", 409), "Ya existe un registro con el mismo teléfono.")

    def test_relations_and_missing_fields(self):
        self.assertIn("El valor de sede indicado no existe", self.detail("/choque/relacion", 409))
        self.assertEqual(self.detail("/choque/en_uso", 409), "No se puede eliminar porque tiene registros asociados en postulaciones.")
        self.assertEqual(self.detail("/choque/falta", 422), "Falta un dato obligatorio: número de documento.")

    def test_validation_inside_a_route_uses_the_field_format(self):
        detail = self.detail("/validacion", 422)
        self.assertEqual(detail[0]["loc"], ["password"])

    def test_user_notice_and_unexpected_error(self):
        self.assertEqual(self.detail("/aviso", 400), "El correo ana@x.com ya se encuentra registrado.")
        fallo = self.detail("/fallo", 500)
        self.assertIn("referencia", fallo)
        self.assertNotIn("detalle interno", fallo)


if __name__ == "__main__":
    unittest.main()
