"""Assess exposure to semiconductor export-control tightening."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    restricted_origin_share = metrics.get("restricted_origin_share", 0.0)
    buffer_stock_months = metrics.get("buffer_stock_months")
    has_alternate_supplier = metrics.get("has_alternate_supplier", False)

    level = "low"
    note = "Supply chain has little exposure to export-control risk."

    if restricted_origin_share >= 0.7 and not has_alternate_supplier:
        level = "critical"
        note = "Majority of chip supply is from a restricted origin with no alternate supplier."
    elif buffer_stock_months is not None and buffer_stock_months < 2 and restricted_origin_share >= 0.4:
        level = "high"
        note = "Less than two months of buffer stock against meaningful restricted exposure."
    elif restricted_origin_share >= 0.3:
        level = "medium"
        note = "Notable share of supply is from a restricted origin."

    return {"topic": "chip_export_controls", "signal_level": level, "summary": note}
