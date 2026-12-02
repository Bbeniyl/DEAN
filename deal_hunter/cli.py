"""Manual, no-API-key feed collection command.

Example:
  python -m deal_hunter.cli --config deal_hunter/feeds.json --output data/deals.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .feed_reader import deduplicate, read_feed, save_snapshot


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect approved public RSS/Atom feeds")
    parser.add_argument("--config", default="deal_hunter/feeds.json")
    parser.add_argument("--output", default="data/deal_hunter_snapshot.json")
    args = parser.parse_args()

    config_path = Path(args.config)
    config = json.loads(config_path.read_text(encoding="utf-8"))
    records = []
    errors = []
    for source in config.get("sources", []):
        name = str(source.get("name", "unnamed source"))
        url = str(source.get("url", ""))
        hosts = source.get("allowed_hosts", [])
        try:
            records.extend(read_feed(url, allowed_hosts=hosts, source_name=name))
        except Exception as exc:
            errors.append({"source": name, "error": f"{type(exc).__name__}: {exc}"})

    unique = deduplicate(records)
    save_snapshot(unique, args.output)
    print(json.dumps({
        "status": "completed_with_errors" if errors else "completed",
        "sources_configured": len(config.get("sources", [])),
        "items_collected": len(records),
        "unique_items": len(unique),
        "errors": errors,
        "output": args.output,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
