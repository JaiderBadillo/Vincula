"""
CP-DOC-001 (RNF-001): los dominios de app/modules no deben depender entre sí en ciclo.

Cuenta toda importación de un dominio hacia otro: absoluta, relativa y también las que están dentro de funciones.
Los modelos ORM viven en app/models (capa de persistencia común) justamente para que no haya ciclos.
"""
import ast
import unittest
from collections import defaultdict
from pathlib import Path

MODULES = Path(__file__).resolve().parents[1] / "app" / "modules"


def domain_graph(root: Path = MODULES) -> dict:
    """{dominio: {dominio_importado: ["archivo:línea", ...]}}"""
    domains = {p.name for p in root.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))}
    graph = defaultdict(lambda: defaultdict(list))
    for file in root.rglob("*.py"):
        rel = file.relative_to(root)
        source = rel.parts[0]
        for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
            targets = []
            if isinstance(node, ast.ImportFrom):
                if node.level:  # relativo: subir node.level - 1 carpetas desde la del archivo
                    base = list(rel.parts[:-1])[:max(0, len(rel.parts) - node.level)]
                    parts = base + (node.module.split(".") if node.module else [])
                    targets = [parts[0]] if parts else [a.name for a in node.names]
                else:
                    parts = (node.module or "").split(".")
                    if parts[:2] == ["app", "modules"]:
                        targets = [parts[2]] if len(parts) > 2 else [a.name for a in node.names]
            elif isinstance(node, ast.Import):
                targets = [a.name.split(".")[2] for a in node.names
                           if a.name.startswith("app.modules.") and len(a.name.split(".")) > 2]
            for target in targets:
                if target in domains and target != source:
                    graph[source][target].append(f"{rel.as_posix()}:{node.lineno}")
    return {d: dict(graph[d]) for d in sorted(domains)}


def find_cycle(graph: dict):
    """Primer ciclo encontrado como lista [a, b, ..., a], o None."""
    state, stack = {}, []

    def visit(node):
        state[node] = "en curso"
        stack.append(node)
        for nxt in sorted(graph.get(node, {})):
            if state.get(nxt) == "en curso":
                return stack[stack.index(nxt):] + [nxt]
            if nxt not in state and (cycle := visit(nxt)):
                return cycle
        stack.pop()
        state[node] = "listo"
        return None

    for node in sorted(graph):
        if node not in state and (cycle := visit(node)):
            return cycle
    return None


class DomainDependenciesTest(unittest.TestCase):
    def test_no_cycles_between_domains(self):
        graph = domain_graph()
        self.assertGreaterEqual(len(graph), 10, "no se encontraron los dominios del backend")
        cycle = find_cycle(graph)
        if cycle:
            where = [f"{a} -> {b}: {graph[a][b][0]}" for a, b in zip(cycle, cycle[1:])]
            self.fail("Ciclo entre dominios: " + " | ".join(where))

    def test_detects_cycles(self):
        self.assertEqual(find_cycle({"a": {"b": []}, "b": {"c": []}, "c": {"a": []}}), ["a", "b", "c", "a"])
        self.assertIsNone(find_cycle({"a": {"b": []}, "b": {"c": []}, "c": {}}))


if __name__ == "__main__":
    unittest.main()
