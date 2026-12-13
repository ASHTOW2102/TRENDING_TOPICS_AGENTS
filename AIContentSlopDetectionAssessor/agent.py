"""Assess how much a content feed is flooded by mass-produced AI content."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    ai_generated_share = metrics.get("ai_generated_share", 0.0)
    publishing_velocity_multiplier = metrics.get("publishing_velocity_multiplier", 1.0)
    originality_score = metrics.get("average_originality_score", 1.0)

    level = "low"
    note = "Feed shows healthy originality with limited AI-generated volume."

    if ai_generated_share >= 0.8 and originality_score < 0.2:
        level = "critical"
        note = "Feed is dominated by low-originality AI-generated content."
    elif ai_generated_share >= 0.5 and publishing_velocity_multiplier >= 5:
        level = "high"
        note = "AI-generated content makes up over half the feed at unusually high publishing velocity."
    elif ai_generated_share >= 0.3:
        level = "medium"
        note = "A notable share of the feed is AI-generated."

    return {"topic": "ai_content_slop", "signal_level": level, "summary": note}
