"""Assess operational disruption risk from an extreme-weather event."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    event_severity = metrics.get("event_severity_index", 0.0)
    hours_to_impact = metrics.get("hours_to_impact")
    site_resilience = metrics.get("site_resilience_rating", 0.5)

    level = "low"
    note = "Weather event poses minimal disruption risk."

    if event_severity >= 0.8 and site_resilience < 0.4:
        level = "critical"
        note = "Severe weather event approaching a low-resilience site."
    elif hours_to_impact is not None and hours_to_impact <= 24 and event_severity >= 0.5:
        level = "high"
        note = "Significant weather event is less than a day from impact."
    elif event_severity >= 0.3:
        level = "medium"
        note = "Moderate weather event is on the radar."

    return {"topic": "extreme_weather", "signal_level": level, "summary": note}
