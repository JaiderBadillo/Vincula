# -*- coding: utf-8 -*-
"""CP-DOC-002 (RF-006, RF-007): solo el superadministrador aprueba, rechaza o pide subsanar empresas e instituciones."""

import inspect
import re
import unittest

import app.main
from fastapi.routing import APIRoute

SUPERADMIN = {"superadmin_vincula", "superadmin"}
DECISION = re.compile(r"/(empresas|instituciones|ies)/\{[^}]+\}/(aprobar|rechazar|solicitar-subsanacion)$")


def allowed_roles(dependant):
    """Roles de todo require_role(...) en el árbol de dependencias de una ruta."""
    roles = set()
    for dep in dependant.dependencies:
        if getattr(dep.call, "__name__", "") == "role_checker":  # otras dependencias son objetos (HTTPBearer)
            roles |= set(inspect.getclosurevars(dep.call).nonlocals["allowed_roles"])
        roles |= allowed_roles(dep)
    return roles


def api_routes(routes):
    """Rutas de la app, entrando en los routers incluidos (FastAPI los guarda sin aplanar)."""
    for route in routes:
        if isinstance(route, APIRoute):
            yield route
        inner = getattr(route, "original_router", None) or getattr(route, "routes", None)
        if inner is not None and not isinstance(route, APIRoute):
            yield from api_routes(getattr(inner, "routes", inner))


class ApprovalRoleTest(unittest.TestCase):
    def test_only_superadmin_decides_on_organizations(self):
        routes = [r for r in api_routes(app.main.app.routes) if DECISION.search(r.path)]
        kinds = {DECISION.search(r.path).group(1) for r in routes}
        self.assertTrue({"empresas", "instituciones"} <= kinds, f"faltan rutas de decisión: {sorted(kinds)}")
        for route in routes:
            roles = allowed_roles(route.dependant)
            self.assertTrue(roles, f"{route.path} no exige rol")
            self.assertLessEqual(roles, SUPERADMIN, f"{route.path} admite {sorted(roles - SUPERADMIN)}")


if __name__ == "__main__":
    unittest.main()
