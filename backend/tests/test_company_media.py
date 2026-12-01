import base64
import os
import unittest
from unittest import mock

from app.modules.companies.media import decode_image, public_image_url

PNG = "data:image/png;base64," + base64.b64encode(b"\x89PNG\r\n\x1a\nxx").decode()


class CompanyMediaTest(unittest.TestCase):
    def test_data_uri_becomes_versioned_link(self):
        with mock.patch.dict(os.environ, {"RENDER_EXTERNAL_URL": "https://api.example.com/"}):
            url = public_image_url("abc", PNG, "logo")
            self.assertTrue(url.startswith("https://api.example.com/api/v1/empresas/imagen/abc/logo?v="))
            self.assertNotEqual(public_image_url("abc", PNG + "A", "logo"), url)  # otra imagen, otra versión

    def test_https_and_empty_values_are_kept(self):
        self.assertEqual(public_image_url("abc", "https://cdn/x.png", "logo"), "https://cdn/x.png")
        self.assertIsNone(public_image_url("abc", None, "logo"))

    def test_decode_image(self):
        self.assertEqual(decode_image(PNG), (b"\x89PNG\r\n\x1a\nxx", "image/png"))
        self.assertIsNone(decode_image("https://cdn/x.png"))


if __name__ == "__main__":
    unittest.main()
