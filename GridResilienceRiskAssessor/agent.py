"""Assess power-grid blackout risk under peak demand conditions."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    reserve_margin_percent = metrics.get("reserve_margin_percent", 20.0)
    forecast_peak_increase_percent = metrics.get("forecast_peak_increase_percent", 0.0)

    level = "low"
    note = "Reserve margin comfortably covers forecast peak demand."

    if reserve_margin_percent < 5 and forecast_peak_increase_percent >= 10:
        level = "critical"
        note = "Reserve margin is razor-thin against a sharp forecast demand increase."
    elif reserve_margin_percent < 10:
        level = "high"
        note = "Reserve margin is thin relative to typical operating norms."
    elif forecast_peak_increase_percent >= 10:
        level = "medium"
        note = "Forecast peak demand is rising sharply even though margin is currently adequate."

    return {"topic": "grid_resilience", "signal_level": level, "summary": note}
