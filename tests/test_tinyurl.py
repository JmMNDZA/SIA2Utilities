import json
import unittest
from unittest.mock import patch

from Application_UrlShortener.tinyurl import (
    TinyUrlError,
    create_tinyurl,
)


class TinyUrlTests(unittest.TestCase):
    @patch("Application_UrlShortener.tinyurl.urlopen")
    def test_create_tinyurl_posts_to_api_and_returns_short_url(self, urlopen):
        response = urlopen.return_value.__enter__.return_value
        response.read.return_value = json.dumps(
            {"data": {"tiny_url": "https://tinyurl.com/example"}}
        ).encode("utf-8")

        short_url = create_tinyurl(
            "https://example.com/page", "test-token"
        )

        self.assertEqual(short_url, "https://tinyurl.com/example")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.tinyurl.com/create")
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(
            request.get_header("Authorization"), "Bearer test-token"
        )
        self.assertEqual(
            json.loads(request.data),
            {"url": "https://example.com/page", "domain": "tinyurl.com"},
        )

    @patch("Application_UrlShortener.tinyurl.urlopen")
    def test_rejects_non_http_urls_without_requesting_api(self, urlopen):
        with self.assertRaises(ValueError):
            create_tinyurl("javascript:alert(1)", "test-token")

        urlopen.assert_not_called()

    @patch("Application_UrlShortener.tinyurl.urlopen")
    def test_reports_http_errors(self, urlopen):
        from urllib.error import HTTPError
        from io import BytesIO

        urlopen.side_effect = HTTPError(
            "https://api.tinyurl.com/create",
            401,
            "Unauthorized",
            {},
            BytesIO(b""),
        )

        with self.assertRaisesRegex(TinyUrlError, "HTTP 401"):
            create_tinyurl("https://example.com", "test-token")


if __name__ == "__main__":
    unittest.main()
