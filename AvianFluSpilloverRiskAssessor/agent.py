"""Assess pandemic-spillover risk from an avian-influenza outbreak."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    mammal_to_mammal_cases = metrics.get("mammal_to_mammal_cases", 0)
    vaccine_stockpile_coverage_percent = metrics.get("vaccine_stockpile_coverage_percent", 0.0)

    level = "low"
    note = "No confirmed mammal-to-mammal transmission detected."

    if mammal_to_mammal_cases >= 5 and vaccine_stockpile_coverage_percent < 10:
        level = "critical"
        note = "Confirmed mammal-to-mammal spread with minimal vaccine stockpile coverage."
    elif mammal_to_mammal_cases >= 1:
        level = "high"
        note = "At least one confirmed mammal-to-mammal transmission event."
    elif metrics.get("unusual_species_cluster_detected", False):
        level = "medium"
        note = "An unusual cross-species case cluster was detected."

    return {"topic": "avian_flu_spillover", "signal_level": level, "summary": note}
