"""Assess compliance exposure to social-media age-verification laws."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    jurisdictions_required = metrics.get("jurisdictions_required", 0)
    jurisdictions_compliant = metrics.get("jurisdictions_compliant", 0)
    days_to_enforcement = metrics.get("days_to_enforcement")

    level = "low"
    note = "Compliance rollout is on track across required jurisdictions."

    if jurisdictions_required <= 0:
        return {"topic": "age_verification_compliance", "signal_level": level, "summary": note}

    gap_ratio = (jurisdictions_required - jurisdictions_compliant) / jurisdictions_required

    if gap_ratio >= 0.5 and days_to_enforcement is not None and days_to_enforcement <= 30:
        level = "critical"
        note = "Over half of required jurisdictions are non-compliant with enforcement imminent."
    elif gap_ratio >= 0.5:
        level = "high"
        note = "Over half of required jurisdictions still lack age-verification compliance."
    elif gap_ratio >= 0.2:
        level = "medium"
        note = "A meaningful share of required jurisdictions are not yet compliant."

    return {"topic": "age_verification_compliance", "signal_level": level, "summary": note}
