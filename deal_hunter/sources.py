"""Provider-neutral search adapter contracts; concrete providers are added after access approval."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Protocol


@dataclass
class SourceResult:
    title: str
    url: str
    snippet: str = ""
    provider: str = ""
    published_at: str | None = None
    retrieved_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    metadata: dict[str, Any] = field(default_factory=dict)


class SearchProvider(Protocol):
    name: str

    def search(self, query: str, *, limit: int = 10, region: str | None = None) -> list[SourceResult]:
        """Search only through the provider's documented, permitted interface."""
        ...


class SourceRegistry:
    """Registry for approved providers. It deliberately has no default web scraper."""
    def __init__(self) -> None:
        self._providers: dict[str, SearchProvider] = {}

    def register(self, provider: SearchProvider) -> None:
        if not getattr(provider, "name", ""):
            raise ValueError("Provider must have a stable name")
        self._providers[provider.name] = provider

    def names(self) -> list[str]:
        return sorted(self._providers)

    def search_all(self, query: str, *, limit_per_provider: int = 10,
                   region: str | None = None) -> list[SourceResult]:
        results: list[SourceResult] = []
        for provider in self._providers.values():
            try:
                results.extend(provider.search(query, limit=limit_per_provider, region=region))
            except Exception:
                # Provider errors should be logged by the worker and must not stop other sources.
                continue
        # Deduplicate by canonical URL string; canonicalization belongs in the provider adapter.
        seen: set[str] = set()
        unique: list[SourceResult] = []
        for result in results:
            key = result.url.strip().lower()
            if key and key not in seen:
                seen.add(key)
                unique.append(result)
        return unique
