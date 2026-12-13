"""Assess satellite collision risk from orbital debris congestion."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    conjunction_events_per_week = metrics.get("conjunction_events_per_week", 0)
    maneuver_fuel_percent = metrics.get("maneuver_fuel_percent", 100.0)

    level = "low"
    note = "Orbital shell shows low conjunction activity."

    if conjunction_events_per_week >= 10 and maneuver_fuel_percent < 20:
        level = "critical"
        note = "High conjunction frequency with critically low maneuver fuel remaining."
    elif conjunction_events_per_week >= 10:
        level = "high"
        note = "Conjunction events are occurring frequently in this orbital shell."
    elif conjunction_events_per_week >= 3:
        level = "medium"
        note = "Conjunction events are becoming noticeable in this orbital shell."

    return {"topic": "space_debris_collision_risk", "signal_level": level, "summary": note}
