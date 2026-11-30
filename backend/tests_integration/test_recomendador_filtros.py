"""
Pruebas INTEGRADAS de RF-011, RF-009 y RF-028 sobre PostgreSQL local. Simulado: el proveedor de embeddings
(vectores deterministas por palabras); la consulta, el coseno y los filtros son los reales.
"""

import hashlib
import math
import re
import unittest
import uuid
from datetime import date, datetime, timedelta, timezone
from unittest.mock import patch

from tests_integration import localdb

localdb.configure_environment()

from tests_integration import fixtures  # noqa: E402
from tests_integration.test_privacidad_sesiones_auditoria import IntegrationCase  # noqa: E402  (carga app.main)
from app.core.config import settings  # noqa: E402
from app.modules.ai_engine import embeddings  # noqa: E402
from app.modules.ai_engine.services import cosine_percent  # noqa: E402

RECOMMENDED = "/api/v1/ia/vacantes-recomendadas"


async def fake_embed(texts):
    vectors = []
    for text in texts:
        vector = [0.0] * 64
        for word in re.findall(r"\w+", text.lower()):
            vector[int(hashlib.sha256(word.encode()).hexdigest(), 16) % 64] += 1.0
        norm = math.sqrt(sum(v * v for v in vector)) or 1.0
        vectors.append([v / norm for v in vector])
    return vectors


async def add_vacancies(db, ids, count, **special):
    """`count` vacantes recientes y una compatible más antigua que todas (fuera de las primeras 50)."""
    now = datetime.now(timezone.utc)
    base = dict(id_empresa=ids["empresa"], id_sede=ids["sede"], id_reclutador_responsable=ids["rec"],
                categoria="Operaciones", tipo_contrato="Término indefinido", nivel_experiencia="Sin experiencia",
                jornada_laboral="Tiempo completo", responsabilidades=["Apoyar"], requisitos=["Excel"],
                fecha_cierre=date.today() + timedelta(days=30), estado="abierta")
    for i in range(count):
        await fixtures.insert(db, "vacantes", id=uuid.uuid4(), codigo_vacante=f"VAC-R-{i}", titulo=f"Auxiliar {i}",
                              descripcion="Apoyo administrativo.", modalidad="Presencial", salario_minimo=1500000,
                              salario_maximo=1800000, publicado_en=now - timedelta(minutes=i), **base)
    old = dict(base, titulo="Analista COBOL remoto", descripcion="Mantenimiento de sistemas COBOL.", modalidad="Remoto",
               salario_minimo=5000000, salario_maximo=5500000, publicado_en=now - timedelta(days=90),
               categoria="Tecnología", requisitos=["COBOL"], **special)
    return await fixtures.insert(db, "vacantes", id=uuid.uuid4(), codigo_vacante="VAC-R-OLD", **old)


class Filtros(IntegrationCase):
    async def test_encuentra_una_oferta_situada_despues_de_las_primeras_50(self):
        old = str(await add_vacancies(self.db, self.ids, 60))
        async with self.client() as c:
            await self.login(c, "u_egresado_c")
            for params in ({"q": "cobol"}, {"modalidad": "Remoto", "salario_min": 4000000},
                           {"salario_min": 4500000, "salario_max": 6000000}):
                with self.subTest(params=params):
                    data = (await c.get(RECOMMENDED, params={"limit": 50, **params})).json()
                    self.assertIn(old, [v["id"] for v in data["vacantes"]])
                    data = (await c.get("/api/v1/vacantes", params={"limit": 50, **params})).json()
                    self.assertIn(old, [v["id"] for v in data["items"]])
            data = (await c.get(RECOMMENDED, params={"limit": 50, "ids": old})).json()
            self.assertEqual([v["id"] for v in data["vacantes"]], [old])
            res = await c.get(RECOMMENDED, params={"limit": 50, "modalidad": "Presencial"})
            self.assertEqual((res.json()["total_coincidencias"], len(res.json()["vacantes"])), (60, 50))
            self.assertIn("catalogo;dur=", res.headers["server-timing"])
            data = (await c.get(RECOMMENDED, params={"q": "no-existe-esto"})).json()
            self.assertEqual(data["vacantes"], [])


class Vectores(IntegrationCase):
    async def asyncSetUp(self):
        await super().asyncSetUp()
        for target, value in (("EMBEDDINGS_ENABLED", True), ("GEMINI_API_KEY", "no-se-usa")):
            patcher = patch.object(settings, target, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.calls = []

        async def counting(texts):
            self.calls.append(list(texts))
            return await fake_embed(texts)

        patcher = patch.object(embeddings, "embed", counting)
        patcher.start()
        self.addCleanup(patcher.stop)

    async def affinity(self):
        async with self.client() as c:
            await self.login(c, "u_egresado_a")
            res = await c.get(f"/api/v1/ia/matching/evaluar/{self.ids['vacante']}")
            self.assertEqual(res.status_code, 200, res.text)
            return res.json()

    async def test_coseno_en_el_calculo_que_ve_el_usuario_y_actualizacion(self):
        await self.db.execute("UPDATE egresados SET titular_profesional='Desarrollador Python SQL' WHERE id=$1", self.ids["egr_a"])
        first = await self.affinity()
        self.assertGreater(first["similitud_semantica"], 0)
        self.assertEqual((first["metodo_afinidad"], first["modelo_embeddings"]), ("semantico+reglas", embeddings.version()))
        expected = round(0.5 * first["puntaje_reglas"] + 0.5 * cosine_percent(first["similitud_semantica"]), 1)
        self.assertAlmostEqual(first["match_score"], expected, places=1)
        rows = await self.db.fetch("SELECT tipo, version, vector FROM vectores_ia ORDER BY tipo")
        self.assertEqual([r["tipo"] for r in rows], ["egresado", "vacante"])
        stored = {r["tipo"]: r["vector"] for r in rows}
        self.assertAlmostEqual(embeddings.cosine(stored["egresado"], stored["vacante"]), first["similitud_semantica"], places=3)
        self.assertNotIn("Egresado Sintético", " ".join(self.calls[0]))
        self.assertNotIn("prueba.example.com", " ".join(self.calls[0]))

        await self.affinity()
        self.assertEqual(len(self.calls), 1, "sin cambios no se vuelve a llamar al proveedor")

        await self.db.execute("UPDATE vacantes SET descripcion='Cocina y repostería' WHERE id=$1", self.ids["vacante"])
        second = await self.affinity()
        self.assertEqual(len(self.calls[1]), 1)
        self.assertNotEqual(second["similitud_semantica"], first["similitud_semantica"])

        await self.db.execute("UPDATE egresados SET titular_profesional='Chef repostero' WHERE id=$1", self.ids["egr_a"])
        await self.affinity()
        self.assertEqual(len(self.calls), 3)

    async def test_proveedor_caido_declara_solo_reglas_y_postular_sigue_funcionando(self):
        async def broken(texts):
            raise TimeoutError

        with patch.object(embeddings, "embed", broken):
            result = await self.affinity()
            self.assertEqual((result["metodo_afinidad"], result["similitud_semantica"]), ("reglas", None))
            async with self.client() as c:
                await self.login(c, "u_egresado_c")
                res = await c.post(f"/api/v1/postulaciones/{self.ids['vacante']}", json={})
                self.assertIn(res.status_code, (200, 201), res.text)

    async def test_supresion_borra_el_vector_del_titular(self):
        await self.affinity()
        async with self.client() as c:
            await self.login(c, "u_egresado_a")
            await c.post("/api/v1/auth/cuenta/configuracion/eliminar-cuenta",
                         json={"contrasena_actual": fixtures.PASSWORD, "confirmacion": "ELIMINAR"})
        self.assertEqual(await self.count("SELECT count(*) FROM vectores_ia WHERE tipo='egresado'"), 0)


del IntegrationCase  # que unittest no vuelva a ejecutar el caso base importado

if __name__ == "__main__":
    unittest.main()
