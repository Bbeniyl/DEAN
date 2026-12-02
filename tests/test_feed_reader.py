import json
import tempfile
import unittest
from pathlib import Path

from deal_hunter.feed_reader import _AllowlistedRedirectHandler, deduplicate, parse_feed, read_feed, save_snapshot


RSS = b"""<?xml version="1.0"?>
<rss version="2.0"><channel><title>Test</title>
<item><title>Used industrial generator</title><link>https://market.example/item/1</link>
<description>Seller listing. Price not independently verified.</description>
<pubDate>Tue, 01 Dec 2026 10:00:00 GMT</pubDate><guid>listing-1</guid></item>
<item><title>Missing link is skipped</title><description>No link</description></item>
</channel></rss>"""

ATOM = b"""<?xml version="1.0"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<entry><title>Wholesale stock lot</title><link href="https://supplier.example/lot/7"/>
<summary>Test summary</summary><updated>2026-12-01T12:00:00Z</updated><id>lot-7</id></entry>
</feed>"""


class FeedReaderTests(unittest.TestCase):
    def test_rss_normalization_and_provenance(self):
        rows = parse_feed(RSS, feed_url="https://market.example/rss", source_name="Test market")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["title"], "Used industrial generator")
        self.assertEqual(rows[0]["source_name"], "Test market")
        self.assertEqual(rows[0]["evidence_status"], "source_claim_unverified")
        self.assertIsNotNone(rows[0]["published_at"])

    def test_atom_namespaces(self):
        rows = parse_feed(ATOM, feed_url="https://supplier.example/feed")
        self.assertEqual(rows[0]["url"], "https://supplier.example/lot/7")
        self.assertEqual(rows[0]["title"], "Wholesale stock lot")

    def test_deduplicate_by_url(self):
        rows = [{"url": "HTTPS://EXAMPLE.COM/a"}, {"url": "https://example.com/a"}, {"url": "https://example.com/b"}]
        self.assertEqual(len(deduplicate(rows)), 2)

    def test_reject_non_allowlisted_and_http_urls(self):
        with self.assertRaises(ValueError):
            read_feed("https://not-approved.example/rss", allowed_hosts=["approved.example"])
        with self.assertRaises(ValueError):
            read_feed("http://approved.example/rss", allowed_hosts=["approved.example"])


    def test_redirect_handler_rejects_unapproved_hosts(self):
        handler = _AllowlistedRedirectHandler(["approved.example"])
        request = __import__("urllib.request", fromlist=["Request"]).Request("https://approved.example/feed")
        with self.assertRaises(ValueError):
            handler.redirect_request(request, None, 302, "Found", {}, "https://other.example/feed")
        with self.assertRaises(ValueError):
            handler.redirect_request(request, None, 302, "Found", {}, "http://approved.example/feed")

    def test_redirect_handler_allows_approved_https_host(self):
        handler = _AllowlistedRedirectHandler(["approved.example"])
        request = __import__("urllib.request", fromlist=["Request"]).Request("https://approved.example/feed")
        redirected = handler.redirect_request(request, None, 302, "Found", {}, "https://approved.example/new-feed")
        self.assertEqual(redirected.full_url, "https://approved.example/new-feed")

    def test_snapshot_is_valid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = save_snapshot([{"title": "בדיקה"}], Path(tmp) / "snapshot.json")
            payload = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(payload["count"], 1)
            self.assertEqual(payload["records"][0]["title"], "בדיקה")


if __name__ == "__main__":
    unittest.main()
