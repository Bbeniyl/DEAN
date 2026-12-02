"""Transparent, conservative scoring. Missing cost evidence never becomes zero."""
from .models import DealCandidate


def estimate_net_profit(candidate: DealCandidate) -> float | None:
    """Return an estimate only when resale, asking price AND costs are known."""
    if (
        candidate.estimated_resale_value is None
        or candidate.asking_price is None
        or candidate.estimated_costs is None
    ):
        return None
    return round(
        candidate.estimated_resale_value - candidate.asking_price - candidate.estimated_costs,
        2,
    )


def score_candidate(candidate: DealCandidate, confidence: float = 0.0) -> int:
    """0-100 opportunity-priority score, not a probability of success."""
    profit = estimate_net_profit(candidate)
    if profit is None or candidate.asking_price is None or candidate.asking_price <= 0:
        return 0
    margin = profit / candidate.asking_price
    margin_points = max(0, min(35, int(margin * 70)))
    evidence_points = min(25, len(candidate.evidence) * 5)
    completeness = sum(v is not None for v in (
        candidate.asking_price, candidate.estimated_resale_value,
        candidate.estimated_costs
    ))
    completeness_points = completeness * 5
    confidence_points = max(0, min(15, int(confidence * 15)))
    risk_penalty = 10 if not candidate.source_url.startswith("https://") else 0
    return max(0, min(100, margin_points + evidence_points +
                      completeness_points + confidence_points - risk_penalty))
