"""Offline ten-role council: prepares a review packet without calling any model API."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .engine import EXPERTS, SYSTEM
from .models import DealCandidate
from .scoring import estimate_net_profit, score_candidate


def build_council_packet(candidate: DealCandidate) -> dict[str, Any]:
    """Create a structured evidence packet for review in ChatGPT or by a human."""
    data = candidate.to_dict()
    missing = []
    for field, label in (
        ("asking_price", "מחיר מבוקש"),
        ("estimated_resale_value", "שווי מכירה משוער"),
        ("estimated_costs", "כל העלויות"),
        ("location", "מיקום"),
        ("seller_details", "פרטי צד נגדי מאומתים"),
    ):
        value = data.get(field)
        if value is None or value == "" or value == {}:
            missing.append(label)
    return {
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "mode": "offline_no_model_api",
        "candidate": data,
        "calculation": {
            "estimated_net_profit": estimate_net_profit(candidate),
            "priority_score": score_candidate(candidate),
            "score_is_probability": False,
        },
        "evidence_gaps": missing,
        "council": [
            {"role": role, "title": title, "task": task}
            for role, title, task in EXPERTS
        ],
        "review_instructions": SYSTEM,
        "required_disclaimer": (
            "נתוני מקור וטענות מוכר אינם עובדות מאומתות. אין לבצע תשלום, "
            "חתימה או התחייבות לפני אימות עצמאי ואישור אנושי."
        ),
    }


def save_council_packet(candidate: DealCandidate, destination: str | Path) -> Path:
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(build_council_packet(candidate), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return path
