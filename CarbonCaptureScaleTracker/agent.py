"""Assess whether a carbon-capture facility is tracking its scale-up targets."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    target_tons_per_year = metrics.get("target_tons_per_year", 0)
    actual_tons_per_year = metrics.get("actual_tons_per_year", 0)

    level = "low"
    note = "No meaningful scale-up target set to measure against."

    if target_tons_per_year <= 0:
        return {"topic": "carbon_capture_scale", "signal_level": level, "summary": note}

    shortfall_ratio = (target_tons_per_year - actual_tons_per_year) / target_tons_per_year

    if shortfall_ratio >= 0.7:
        level = "critical"
        note = "Facility is running at less than a third of its announced capture target."
    elif shortfall_ratio >= 0.4:
        level = "high"
        note = "Facility is significantly behind its announced capture target."
    elif shortfall_ratio >= 0.15:
        level = "medium"
        note = "Facility is moderately behind its announced capture target."
    else:
        note = "Facility throughput is tracking close to its announced target."

    return {"topic": "carbon_capture_scale", "signal_level": level, "summary": note}
