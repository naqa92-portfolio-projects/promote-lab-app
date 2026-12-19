import json
import unittest

from main import hue, respond

PROD = {"ENVIRONMENT": "prod", "VERSION": "v12", "IMAGE_DIGEST": "sha256:0123456789abcdef0123"}


class RespondTest(unittest.TestCase):
    def test_version_reports_what_runs(self):
        status, _, body = respond("/version", PROD)

        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"environment": "prod", "version": "v12", "digest": "sha256:0123456789abcdef0123"})

    def test_page_shows_environment_version_and_short_digest(self):
        status, _, body = respond("/", PROD)

        self.assertEqual(status, 200)
        self.assertIn("<p>prod</p>", body)
        self.assertIn("<h1>v12</h1>", body)
        self.assertIn("<code>sha256:0123456789ab</code>", body)

    def test_page_escapes_values(self):
        _, _, body = respond("/", {"VERSION": "<script>"})

        self.assertNotIn("<script>", body)

    def test_unknown_path_is_404(self):
        self.assertEqual(respond("/admin", PROD)[0], 404)

    def test_failure_rate_breaks_pages_but_not_health(self):
        broken = PROD | {"FAILURE_RATE": "0.3"}

        self.assertEqual(respond("/", broken, draw=lambda: 0.29)[0], 500)
        self.assertEqual(respond("/", broken, draw=lambda: 0.30)[0], 200)
        self.assertEqual(respond("/healthz", broken, draw=lambda: 0.0)[0], 200)

    def test_color_is_stable_per_version(self):
        self.assertEqual(hue("v12"), hue("v12"))
        self.assertNotEqual(hue("v12"), hue("v13"))


if __name__ == "__main__":
    unittest.main()
