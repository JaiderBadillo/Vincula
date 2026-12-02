"""Foto del egresado en vistas de terceros: enlace firmado, solo para ese egresado, sin las fotos de Google."""
import base64
import importlib
import unittest
import uuid
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

from fastapi import HTTPException

from app.core.graduate_photo import decode_photo, photo_url, token_allows

router = importlib.import_module("app.modules.graduates.router")
JPEG = "data:image/jpeg;base64," + base64.b64encode(b"\xff\xd8\xff-foto").decode()


def egresado(photo=None, avatar=None):
    return SimpleNamespace(id=uuid.uuid4(), perfil_adicional={"photo": photo} if photo else {}, url_avatar=avatar)


class PhotoUrlTests(unittest.TestCase):
    def test_uploaded_photo_becomes_a_signed_link_only_for_that_graduate(self):
        e = egresado(JPEG)
        url = photo_url(e)
        self.assertIn(f"/api/v1/egresados/foto/{e.id}?t=", url)
        token = url.split("?t=")[1]
        self.assertTrue(token_allows(token, e.id))
        self.assertFalse(token_allows(token, uuid.uuid4()))
        self.assertFalse(token_allows("no-es-un-token", e.id))
        self.assertEqual(photo_url(e), url)  # mismo enlace durante el día: el navegador lo guarda

    def test_google_avatar_is_ignored_and_external_https_is_kept(self):
        self.assertIsNone(photo_url(egresado(avatar="https://lh3.googleusercontent.com/a/x")))
        self.assertEqual(photo_url(egresado(avatar="https://cdn.example.com/a.jpg")), "https://cdn.example.com/a.jpg")
        self.assertIsNone(photo_url(egresado()))
        self.assertIsNone(photo_url(None))

    def test_decode(self):
        self.assertEqual(decode_photo(JPEG), (b"\xff\xd8\xff-foto", "image/jpeg"))
        self.assertIsNone(decode_photo("https://x/y.jpg"))


class PhotoRouteTests(unittest.IsolatedAsyncioTestCase):
    def db(self, extra):
        result = MagicMock()
        result.scalar_one_or_none.return_value = extra
        return SimpleNamespace(execute=AsyncMock(return_value=result))

    async def test_valid_link_returns_the_image(self):
        e = egresado(JPEG)
        token = photo_url(e).split("?t=")[1]
        response = await router.graduate_photo(e.id, token, self.db(e.perfil_adicional))
        self.assertEqual((response.body, response.media_type), (b"\xff\xd8\xff-foto", "image/jpeg"))

    async def test_another_graduates_link_is_refused(self):
        e = egresado(JPEG)
        token = photo_url(e).split("?t=")[1]
        with self.assertRaises(HTTPException) as error:
            await router.graduate_photo(uuid.uuid4(), token, self.db(e.perfil_adicional))
        self.assertEqual(error.exception.status_code, 404)


if __name__ == "__main__":
    unittest.main()
