"""Assess progress of a central bank digital currency pilot toward rollout."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    merchant_acceptance_percent = metrics.get("merchant_acceptance_percent", 0.0)
    daily_active_users = metrics.get("daily_active_users", 0)

    level = "low"
    note = "Pilot is in early, low-adoption stages."

    if merchant_acceptance_percent >= 70 and daily_active_users >= 1_000_000:
        level = "critical"
        note = "Pilot has reached near-national merchant acceptance and adoption scale."
    elif merchant_acceptance_percent >= 40:
        level = "high"
        note = "Merchant acceptance has crossed a significant adoption threshold."
    elif merchant_acceptance_percent >= 15:
        level = "medium"
        note = "Merchant acceptance is building steadily."

    return {"topic": "cbdc_adoption", "signal_level": level, "summary": note}
