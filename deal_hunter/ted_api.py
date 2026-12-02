"""Anonymous, read-only client for the official TED published-notice Search API.

Only published procurement notices are queried. This module never submits or
changes notices. Network calls are opt-in; tests use mocked responses.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any

API_URL = "https://api.ted.europa.eu/v3/notices/search"
USER_AGENT = "DEAL-HUNTER-by-DEAN/0.1 (public-data-reuse)"
MAX_RESPONSE_BYTES = 4_000_000
DEFAULT_FIELDS = [
    "publication-number",
    "publication-date",
    "notice-title",
    "notice-type",
    "buyer-name",
    "buyer-country",
]


def _language_text(value: Any, language: str = "eng") -> str:
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        preferred = value.get(language)
        if isinstance(preferred, str) and preferred.strip():
            return preferred.strip()
        for candidate in value.values():
            if isinstance(candidate, str) and candidate.strip():
                return candidate.strip()
    return ""


def normalize_notice(notice: dict[str, Any]) -> dict[str, Any]:
    """Keep source facts and raw fields; do not infer price, award, or profitability."""
    number = notice.get("publication-number") or notice.get("publicationNumber")
    title = _language_text(notice.get("notice-title") or notice.get("title"))
    return {
        "source": "TED — Tenders Electronic Daily",
        "publication_number": number,
        "title": title,
        "publication_date": notice.get("publication-date"),
        "notice_type": notice.get("notice-type"),
        "buyer_name": _language_text(notice.get("buyer-name")),
        "buyer_country": notice.get("buyer-country"),
        "url": notice.get("notice-url"),
        "evidence_status": "official_public_notice_unverified_opportunity",
        "raw": notice,
    }


def search_notices(
    query: str,
    *,
    limit: int = 25,
    page: int = 1,
    fields: list[str] | None = None,
    opener=None,
) -> list[dict[str, Any]]:
    """Search TED notices with its documented anonymous Search API.

    Query must use TED Expert Search syntax. The caller controls the query;
    this function caps page size and response size and never follows a
    non-HTTPS or off-host redirect.
    """
    if not isinstance(query, str) or not query.strip():
        raise ValueError("A non-empty TED Expert Search query is required")
    if not 1 <= limit <= 100:
        raise ValueError("limit must be between 1 and 100")
    if page < 1:
        raise ValueError("page must be at least 1")

    payload = {
        "query": query.strip(),
        "fields": fields or DEFAULT_FIELDS,
        "page": page,
        "limit": limit,
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    client = opener or urllib.request.build_opener()
    try:
        with client.open(request, timeout=30) as response:
            final_url = response.geturl()
            if not final_url.startswith("https://api.ted.europa.eu/"):
                raise ValueError("TED API redirected outside its approved HTTPS host")
            raw = response.read(MAX_RESPONSE_BYTES + 1)
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RuntimeError(f"TED Search API request failed: {exc}") from exc

    if len(raw) > MAX_RESPONSE_BYTES:
        raise ValueError("TED API response exceeded the configured size limit")
    decoded = json.loads(raw.decode("utf-8"))
    notices = decoded.get("notices", [])
    if not isinstance(notices, list):
        raise ValueError("Unexpected TED API response: notices must be a list")
    return [normalize_notice(item) for item in notices if isinstance(item, dict)]
