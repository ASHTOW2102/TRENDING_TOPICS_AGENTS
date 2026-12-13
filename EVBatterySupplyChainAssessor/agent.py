"""Assess EV battery supply-chain concentration risk."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    single_source_share = metrics.get("single_source_share", 0.0)
    recycled_material_share = metrics.get("recycled_material_share", 0.0)

    level = "low"
    note = "Battery material sourcing is reasonably diversified."

    if single_source_share >= 0.8 and recycled_material_share < 0.1:
        level = "critical"
        note = "Battery materials are heavily single-sourced with negligible recycled offset."
    elif single_source_share >= 0.6:
        level = "high"
        note = "Majority of battery materials trace to a single source."
    elif single_source_share >= 0.4:
        level = "medium"
        note = "A sizable share of battery materials trace to a single source."

    return {"topic": "ev_battery_supply_chain", "signal_level": level, "summary": note}
