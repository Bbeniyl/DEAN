"""Safe, dependency-free RSS/Atom ingestion for approved public feeds.

This module intentionally does not crawl arbitrary websites. Feed hosts must be
explicitly allow-listed by the operator. Network access is limited by timeout,
response-size cap, and a descriptive User-Agent.
"""
from __future__ import annotations

import hashlib
import json
import socket
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Iterable

USER_AGENT = "DEAL-HUNTER-by-DEAN/0.1 (+public-feed-reader)"
MAX_BYTES = 1_500_000
TIMEOUT_SECONDS = 12


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def _child_text(element: ET.Element, *names: str) -> str:
    wanted = {n.lower() for n in names}
    for child in list(element):
        if _local_name(child.tag) in wanted:
            if _local_name(child.tag) == "link":
                href = child.attrib.get("href")
                if href:
                    return href.strip()
            return (child.text or "").strip()
    return ""


def _entry_link(element: ET.Element) -> str:
    for child in list(element):
        if _local_name(child.tag) != "link":
            continue
        href = child.attrib.get("href")
        rel = child.attrib.get("rel", "alternate")
        if href and rel in ("alternate", ""):
            return href.strip()
        if child.text and child.text.strip():
            return child.text.strip()
    return ""


def _parse_date(value: str) -> str | None:
    if not value:
        return None
    try:
        parsed = parsedate_to_datetime(value)
    except (TypeError, ValueError, OverflowError):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc).isoformat(timespec="seconds")


def _allowed(url: str, allowed_hosts: Iterable[str]) -> bool:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        return False
    host = parsed.hostname.lower().rstrip(".")
    return any(host == item.lower().rstrip(".") for item in allowed_hosts)


class _AllowlistedRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Permit redirects only when every destination remains explicitly approved."""

    def __init__(self, allowed_hosts: Iterable[str]):
        super().__init__()
        self.allowed_hosts = tuple(allowed_hosts)

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not _allowed(newurl, self.allowed_hosts):
            raise ValueError("Feed redirect target is not HTTPS or is not allow-listed")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _fetch(url: str, *, allowed_hosts: Iterable[str]) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/atom+xml, application/rss+xml, application/xml, text/xml"})
    opener = urllib.request.build_opener(_AllowlistedRedirectHandler(allowed_hosts))
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
            final_url = response.geturl()
            if not _allowed(final_url, allowed_hosts):
                raise ValueError("Feed redirected to a host that is not allow-listed")
            data = response.read(MAX_BYTES + 1)
    except (urllib.error.URLError, socket.timeout) as exc:
        raise RuntimeError(f"Feed fetch failed: {exc}") from exc
    if len(data) > MAX_BYTES:
        raise ValueError(f"Feed exceeds {MAX_BYTES} bytes")
    return data


def parse_feed(xml_bytes: bytes, *, feed_url: str, source_name: str = "") -> list[dict]:
    """Parse RSS 2.0 or Atom entries into normalized, evidence-preserving records."""
    root = ET.fromstring(xml_bytes)
    retrieved = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entries = [node for node in root.iter() if _local_name(node.tag) in ("item", "entry")]
    results = []
    for item in entries:
        title = _child_text(item, "title")
        link = _entry_link(item) or _child_text(item, "link")
        description = _child_text(item, "description", "summary", "content", "encoded")
        published = _child_text(item, "pubdate", "published", "updated", "date")
        guid = _child_text(item, "guid", "id")
        if not title or not link:
            continue
        absolute_link = urllib.parse.urljoin(feed_url, link)
        stable = guid or absolute_link
        fingerprint = hashlib.sha256(stable.encode("utf-8")).hexdigest()[:24]
        results.append({
            "id": fingerprint,
            "title": title[:500],
            "url": absolute_link,
            "description": description[:4000],
            "published_at": _parse_date(published),
            "retrieved_at": retrieved,
            "source_name": source_name or urllib.parse.urlparse(feed_url).hostname,
            "feed_url": feed_url,
            "evidence_status": "source_claim_unverified",
        })
    return results


def read_feed(url: str, *, allowed_hosts: Iterable[str], source_name: str = "") -> list[dict]:
    if not _allowed(url, allowed_hosts):
        raise ValueError("Feed URL must be HTTPS and its host must be explicitly allow-listed")
    return parse_feed(_fetch(url, allowed_hosts=allowed_hosts), feed_url=url, source_name=source_name)


def deduplicate(records: Iterable[dict]) -> list[dict]:
    seen: set[str] = set()
    output = []
    for record in records:
        key = (record.get("url") or "").strip().casefold()
        if key and key not in seen:
            seen.add(key)
            output.append(record)
    return output


def save_snapshot(records: list[dict], destination: str | Path) -> Path:
    """Write a portable JSON snapshot. Caller chooses a persistent destination."""
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "count": len(records),
        "records": records,
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path
