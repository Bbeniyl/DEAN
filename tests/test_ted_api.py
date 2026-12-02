import json
import unittest
from unittest.mock import MagicMock

from deal_hunter.ted_api import normalize_notice, search_notices


class TedApiTests(unittest.TestCase):
    def test_normalizes_multilingual_notice_without_inventing_values(self):
        result = normalize_notice({
            "publication-number": "123456-2026",
            "publication-date": "2026-12-01",
            "notice-title": {"eng": "Supply of equipment", "deu": "Ausrüstung"},
            "buyer-name": {"eng": "Public Buyer"},
        })
        self.assertEqual(result["title"], "Supply of equipment")
        self.assertEqual(result["publication_number"], "123456-2026")
        self.assertIsNone(result["url"])
        self.assertEqual(result["evidence_status"], "official_public_notice_unverified_opportunity")
        self.assertNotIn("profit", result)

    def test_search_posts_expected_read_only_query(self):
        response = MagicMock()
        response.geturl.return_value = "https://api.ted.europa.eu/v3/notices/search"
        response.read.return_value = json.dumps({
            "notices": [{"publication-number": "123", "notice-title": {"eng": "Test"}}]
        }).encode()
        response.__enter__.return_value = response
        response.__exit__.return_value = False
        opener = MagicMock()
        opener.open.return_value = response

        results = search_notices("publication-date=20261201", limit=5, opener=opener)

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Test")
        request = opener.open.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.ted.europa.eu/v3/notices/search")
        self.assertEqual(json.loads(request.data)["limit"], 5)

    def test_rejects_empty_query_and_excessive_limit(self):
        with self.assertRaises(ValueError):
            search_notices(" ")
        with self.assertRaises(ValueError):
            search_notices("publication-date=20261201", limit=101)

    def test_rejects_redirect_outside_ted(self):
        response = MagicMock()
        response.geturl.return_value = "https://example.com/redirected"
        response.read.return_value = b'{"notices": []}'
        response.__enter__.return_value = response
        response.__exit__.return_value = False
        opener = MagicMock()
        opener.open.return_value = response
        with self.assertRaises(ValueError):
            search_notices("publication-date=20261201", opener=opener)


if __name__ == "__main__":
    unittest.main()
