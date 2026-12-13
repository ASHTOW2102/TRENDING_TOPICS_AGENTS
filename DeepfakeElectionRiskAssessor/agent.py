"""Assess deepfake/misinformation risk around an election."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    synthetic_score = metrics.get("synthetic_media_score", 0.0)
    days_to_vote = metrics.get("days_to_election")
    share_count = metrics.get("share_count", 0)

    level = "low"
    note = "No meaningful synthetic-media signal detected."

    if synthetic_score >= 0.8 and days_to_vote is not None and days_to_vote <= 7:
        level = "critical"
        note = "High-confidence deepfake circulating within a week of the election."
    elif synthetic_score >= 0.6 and share_count >= 10000:
        level = "high"
        note = "Likely synthetic content is spreading at high volume."
    elif synthetic_score >= 0.4:
        level = "medium"
        note = "Content shows moderate signs of synthetic manipulation."

    return {"topic": "deepfake_election_risk", "signal_level": level, "summary": note}
