"""Correos, teléfonos y documentos no salen hacia el proveedor de IA (Copiloto ni embeddings)."""

import json
import unittest
from unittest.mock import patch

import httpx

from app.modules.ai_engine import chat, embeddings
from app.modules.ai_engine.redaction import redact_contact

CV = ("Ana Pérez · ana.perez+cv@uts.edu.co · Cel. +57 300 123 4567 · C.C. 1.096.065.488 · "
      "linkedin.com/in/ana-perez. Soporte técnico 2019 - 2023; atendí 20 solicitudes diarias.")
SECRETS = ("ana.perez", "300 123 4567", "1.096.065.488", "linkedin.com/in")


class RedactContactTest(unittest.TestCase):
    def test_oculta_contacto_y_documento(self):
        text = redact_contact(CV)
        for secret in SECRETS:
            self.assertNotIn(secret, text)
        self.assertIn("[correo]", text)
        self.assertIn("[teléfono]", text)
        self.assertIn("[documento]", text)

    def test_conserva_lo_que_no_es_contacto(self):
        kept = ["Soporte técnico 2019 - 2023", "inicio 2021-03-15", "salario $2.400.000", "2.400.000 COP",
                "Calle 45 # 23-10", "20 solicitudes diarias, 15%", "https://github.com/ana", "código 300123"]
        for text in kept:
            self.assertEqual(redact_contact(text), text)
        self.assertEqual(redact_contact("Fijo (607) 634 0000"), "Fijo [teléfono]")


class ProviderPayloadTest(unittest.IsolatedAsyncioTestCase):
    async def test_copiloto_no_envia_contacto_del_cv_ni_del_chat(self):
        sent = {}

        def handler(request):
            sent["body"] = request.content.decode()
            return httpx.Response(200, json={"candidates": [{"finishReason": "STOP", "content": {"parts": [{"text": "Listo."}]}}]})

        real_client = httpx.AsyncClient
        payload = chat.ChatRequest(message="Mi correo es ana.perez+cv@uts.edu.co, ¿lo pongo arriba?", cv_text=CV,
                                   history=[chat.ChatMessage(role="user", content="Llámame al 300 123 4567"),
                                            chat.ChatMessage(role="assistant", content="Entendido.")])
        with patch.object(chat.settings, "GEMINI_API_KEY", "test-key"), patch.object(
            chat.httpx, "AsyncClient", side_effect=lambda **kw: real_client(transport=httpx.MockTransport(handler), **kw)
        ):
            await chat.generate_reply(payload, sources=chat.retrieve("Evalúa mi hoja de vida", CV))
        body = json.loads(sent["body"])
        text = json.dumps(body, ensure_ascii=False)
        for secret in SECRETS:
            self.assertNotIn(secret, text)
        self.assertIn("Soporte técnico", text)

    async def test_embeddings_no_envian_contacto(self):
        sent = {}

        def handler(request):
            sent["body"] = request.content.decode()
            return httpx.Response(200, json={"embeddings": [{"values": [0.1, 0.2]}]})

        real_client = httpx.AsyncClient
        with patch.object(embeddings.httpx, "AsyncClient",
                          side_effect=lambda **kw: real_client(transport=httpx.MockTransport(handler), **kw)):
            await embeddings.embed(["Biografía: escríbeme a ana.perez+cv@uts.edu.co o al 3001234567"])
        self.assertNotIn("ana.perez", sent["body"])
        self.assertNotIn("3001234567", sent["body"])


if __name__ == "__main__":
    unittest.main()
