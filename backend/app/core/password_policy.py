"""
Estándar único de contraseña para crear o cambiar una (no para iniciar sesión: las antiguas siguen sirviendo).

De 8 a 72 caracteres (bcrypt solo usa los primeros 72 bytes y descarta el resto sin avisar), con al
menos una letra, un número y un símbolo. La web aplica la misma regla en frontend/src/utils/passwordPolicy.js.
"""

import re
from typing import Annotated, Optional

from pydantic import AfterValidator


def password_problem(value: str) -> Optional[str]:
    """Qué le falta a la contraseña, o None si cumple."""
    if len(value) < 8:
        return "La contraseña debe tener al menos 8 caracteres."
    if len(value.encode("utf-8")) > 72:
        return "La contraseña no puede superar 72 caracteres."
    if not re.search(r"[^\W\d_]", value):
        return "La contraseña debe incluir al menos una letra."
    if not re.search(r"\d", value):
        return "La contraseña debe incluir al menos un número."
    if not re.search(r"[^\w\s]|_", value):
        return "La contraseña debe incluir al menos un símbolo (por ejemplo ! # $ % * ? _)."
    return None


def _check(value: str) -> str:
    problem = password_problem(value)
    if problem:
        raise ValueError(problem)
    return value


StrongPassword = Annotated[str, AfterValidator(_check)]
