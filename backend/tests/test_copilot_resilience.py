"""Copiloto: citas (RF-037), presupuesto total (RNF-012) y cortacircuitos (RNF-010). Proveedor SIMULADO."""

import asyncio
import importlib
import time
import unittest
from unittest.mock import patch

import httpx
from fastapi import FastAPI

from app.core.circuit import CircuitBreaker
from app.core.dependencies import get_current_user

chat = importlib.import_module("app.modules.ai_engine.chat")
from app.modules.ai_engine.career_retrieval import retrieve

OK = {"candidates": [{"content": {"parts": [{"text": "Usa verbos de acción [F1]. Dato sin respaldo [F9]."}]}}]}


class Clock:
    now = 1000.0

    def __call__(self):
        return self.now


class CitationTests(unittest.TestCase):
    def test_identificadores_estables_con_procedencia_version_y_permiso(self):
        cv = "Experiencia en ventas y manejo de caja durante la práctica empresarial."
        first, second = retrieve("evalúa mi hoja de vida", cv), retrieve("evalúa mi hoja de vida", cv)
        self.assertEqual([d["stable_id"] for d in first], [d["stable_id"] for d in second])
        self.assertTrue(any(d["stable_id"].startswith("cv:") for d in first))
        self.assertTrue(any(d["stable_id"].startswith("guia:") for d in first))
        for doc in first:
            self.assertTrue(doc["procedencia"] and doc["version"] and doc["permiso"], doc["id"])

    def test_distingue_recuperado_de_citado_y_anula_citas_inventadas(self):
        sources = retrieve("preparar entrevista por competencias")
        reply, fragments, used, invalid = chat.cite("A [F1]. B [F1, F42]. C [F77].", sources)
        self.assertEqual((used, invalid), (["F1"], ["F42", "F77"]))
        self.assertEqual(reply, "A [F1]. B [F1]. C [sin fuente].")
        self.assertEqual([f.citado for f in fragments], [True] + [False] * (len(sources) - 1))


class AffinityScaleTests(unittest.TestCase):
    def test_el_coseno_se_reescala_con_los_limites_calibrados(self):
        from app.modules.ai_engine.services import cosine_percent
        self.assertEqual((cosine_percent(0.5), cosine_percent(0.78), cosine_percent(0.92), cosine_percent(0.99)), (0, 0, 100, 100))
        self.assertAlmostEqual(cosine_percent(0.85), 50, places=6)


class BreakerTests(unittest.TestCase):
    def test_tres_fallos_en_30_s_abren_y_una_prueba_recupera(self):
        clock = Clock()
        breaker = CircuitBreaker(clock=clock)
        for _ in range(3):
            self.assertEqual(breaker.retry_after(), 0)
            breaker.failure()
            clock.now += 10  # 20 s entre el primero y el tercero
        self.assertGreater(breaker.retry_after(), 0)
        clock.now += 30
        self.assertEqual(breaker.retry_after(), 0, "concede una prueba")
        self.assertGreater(breaker.retry_after(), 0, "solo una")
        breaker.success()
        self.assertEqual(breaker.retry_after(), 0)

    def test_fallos_espaciados_no_abren(self):
        clock = Clock()
        breaker = CircuitBreaker(clock=clock)
        for _ in range(5):
            breaker.failure()
            clock.now += 16
        self.assertEqual(breaker.retry_after(), 0)


class EndpointTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.app = FastAPI()
        self.app.include_router(chat.router)
        self.app.get("/otra")(lambda: {"ok": True})
        self.app.dependency_overrides[get_current_user] = lambda: {"rol": "egresado", "sub": "prueba"}
        self.clock, self.calls = Clock(), 0
        self.handler = lambda request: httpx.Response(200, json=OK)
        real_client = httpx.AsyncClient

        async def route(request):
            self.calls += 1
            result = self.handler(request)
            return await result if asyncio.iscoroutine(result) else result

        def provider_client(**kwargs):
            return real_client(transport=httpx.MockTransport(route), **kwargs)

        self.client = real_client(transport=httpx.ASGITransport(app=self.app), base_url="http://prueba")
        for target, name, value in ((chat.settings, "GEMINI_API_KEY", "clave-de-prueba"), (chat.httpx, "AsyncClient", provider_client),
                                    (chat, "breaker", CircuitBreaker(clock=self.clock)), (chat.database, "AsyncSessionLocal", None)):
            patcher = patch.object(target, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    async def ask(self):
        return await self.client.post("/chat", json={"message": "¿Cómo escribo logros en mi hoja de vida?"})

    async def test_respuesta_con_fuentes_recuperadas_y_citadas(self):
        data = (await self.ask()).json()
        self.assertEqual((data["citadas"], data["citas_no_validas"], data["sin_evidencia"]), (["F1"], ["F9"], False))
        self.assertGreater(len(data["fragmentos"]), 1)
        self.assertNotIn("F9", data["reply"])

    async def test_respuesta_sin_citas_se_marca_sin_evidencia(self):
        self.handler = lambda r: httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": "No tengo una fuente sobre esto."}]}}]})
        self.assertTrue((await self.ask()).json()["sin_evidencia"])

    async def test_proveedor_lento_respeta_el_presupuesto_total_y_cancela(self):
        cancelled = []

        async def slow():
            try:
                await asyncio.sleep(30)
            except asyncio.CancelledError:
                cancelled.append(True)
                raise

        self.handler = lambda r: slow()
        with patch.object(chat.settings, "COPILOT_BUDGET_SECONDS", 0.4):
            started = time.perf_counter()
            response = await self.ask()
        self.assertEqual(response.status_code, 504)
        self.assertLess(time.perf_counter() - started, 2.0)
        self.assertEqual(cancelled, [True])

    async def test_reintentos_dentro_del_mismo_presupuesto(self):
        async def timeout_then_hang():
            if self.calls == 1:
                raise httpx.ReadTimeout("lento")
            await asyncio.sleep(30)

        self.handler = lambda r: timeout_then_hang()
        with patch.object(chat.settings, "COPILOT_BUDGET_SECONDS", 0.4), patch.object(chat.settings, "GEMINI_CHAT_MODEL", "gemini-3.5-flash"):
            self.assertEqual((await self.ask()).status_code, 504)
        self.assertEqual(self.calls, 2)

    def test_el_presupuesto_nunca_supera_45_segundos(self):
        self.assertEqual(chat.MAX_BUDGET_SECONDS, 45.0)
        self.assertLessEqual(chat.settings.COPILOT_BUDGET_SECONDS, 45.0)

    async def test_429_error_de_servicio_y_vacia(self):
        for response, expected in ((httpx.Response(429), 429), (httpx.Response(500), 502),
                                   (httpx.Response(200, json={"candidates": []}), 502)):
            chat.breaker.reset()
            self.handler = lambda r, response=response: response
            self.assertEqual((await self.ask()).status_code, expected)

    async def test_tres_fallos_degradan_sin_llamar_al_proveedor_y_luego_recupera(self):
        self.handler = lambda r: httpx.Response(429)
        for _ in range(3):
            self.assertEqual((await self.ask()).status_code, 429)
            self.clock.now += 5
        calls = self.calls
        response = await self.ask()
        self.assertEqual((response.status_code, response.json()["detail"]["codigo"]), (503, "COPILOTO_DEGRADADO"))
        self.assertIn("retry-after", response.headers)
        self.assertEqual(self.calls, calls, "abierto: no se intenta")
        self.assertEqual((await self.client.get("/otra")).status_code, 200, "las rutas no relacionadas siguen")
        self.clock.now += 31
        self.handler = lambda r: httpx.Response(200, json=OK)
        self.assertEqual((await self.ask()).status_code, 200)
        self.assertEqual((await self.ask()).status_code, 200)

    async def test_conserva_el_contexto_por_turnos(self):
        import json
        seen = {}

        def handler(request):
            seen.update(json.loads(request.content))
            return httpx.Response(200, json=OK)

        self.handler = handler
        history = [{"role": "user", "content": "Practiquemos para analista de datos"},
                   {"role": "assistant", "content": "¿Qué proyecto de datos hiciste?"}]
        await self.client.post("/chat", json={"message": "Hice un tablero en Excel", "history": history})
        texts = [c["parts"][0]["text"] for c in seen["contents"]]
        self.assertEqual(texts[-3:], [history[0]["content"], history[1]["content"], "Hice un tablero en Excel"])
        self.assertIn("exactamente una pregunta por turno", seen["systemInstruction"]["parts"][0]["text"])


if __name__ == "__main__":
    unittest.main()
