"""Typed domain models for opportunity research and review."""
from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class DealCandidate:
    title: str
    source_url: str
    description: str = ""
    asking_price: float | None = None
    currency: str = "ILS"
    estimated_resale_value: float | None = None
    estimated_costs: float | None = None
    location: str = ""
    seller_details: dict[str, Any] = field(default_factory=dict)
    evidence: list[str] = field(default_factory=list)
    source_type: str = "public_web"
    captured_at: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ExpertOpinion:
    role: str
    conclusion: str
    strengths: list[str] = field(default_factory=list)
    risks: list[str] = field(default_factory=list)
    questions: list[str] = field(default_factory=list)
    confidence: float = 0.0
    evidence_needed: list[str] = field(default_factory=list)


@dataclass
class DealReview:
    candidate: dict[str, Any]
    opinions: list[ExpertOpinion]
    decision: str
    summary: str
    next_steps: list[str]
    stop_conditions: list[str]
    estimated_net_profit: float | None
    score: int
    confidence: float
    disclaimer: str = (
        "AI research only. Estimates are not verified facts or guaranteed returns. "
        "Verify ownership, condition, demand, costs, legal requirements and counterparties "
        "independently before committing money."
    )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
