"""Assess a product line's margin exposure to new tariffs."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    tariff_rate_percent = metrics.get("new_tariff_rate_percent", 0.0)
    import_cost_share = metrics.get("import_cost_share", 0.0)
    can_reroute_sourcing = metrics.get("can_reroute_sourcing", False)

    level = "low"
    note = "Tariff exposure is minimal for this product line."

    exposure = tariff_rate_percent * import_cost_share
    if exposure >= 20 and not can_reroute_sourcing:
        level = "critical"
        note = "Severe tariff cost exposure with no feasible sourcing reroute."
    elif exposure >= 10:
        level = "high"
        note = "Tariff exposure is high enough to materially affect margin."
    elif exposure >= 4:
        level = "medium"
        note = "Tariff exposure is starting to bite into margin."

    return {"topic": "tariff_deglobalization_impact", "signal_level": level, "summary": note}
