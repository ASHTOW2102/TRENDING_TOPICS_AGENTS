"""Assess exposure to missed AI-regulation compliance deadlines."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    risk_tier = metrics.get("risk_tier", "minimal")
    days_left = metrics.get("days_to_deadline")
    has_conformity_assessment = metrics.get("has_conformity_assessment", False)

    level = "low"
    note = "No near-term regulatory deadline risk detected."

    high_risk_tiers = {"high", "unacceptable"}
    if risk_tier in high_risk_tiers and not has_conformity_assessment:
        level = "critical"
        note = "High-risk AI system lacks a conformity assessment."
    elif days_left is not None and days_left <= 30 and risk_tier in high_risk_tiers:
        level = "high"
        note = f"High-risk system has only {days_left} days to its compliance deadline."
    elif days_left is not None and days_left <= 90:
        level = "medium"
        note = f"Compliance deadline is {days_left} days away."

    return {"topic": "ai_regulation", "signal_level": level, "summary": note}
