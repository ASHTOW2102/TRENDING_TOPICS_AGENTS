"""Assess regional shortage risk for high-demand GLP-1 medications."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    demand_surge_ratio = metrics.get("demand_surge_ratio", 1.0)
    weeks_of_stock = metrics.get("weeks_of_stock")
    allocation_increase = metrics.get("manufacturer_allocation_increase", 0.0)

    level = "low"
    note = "Regional supply looks stable against demand."

    if weeks_of_stock is not None and weeks_of_stock < 1 and demand_surge_ratio >= 1.5:
        level = "critical"
        note = "Less than a week of stock remains against surging demand."
    elif demand_surge_ratio >= 1.5 and allocation_increase < 0.1:
        level = "high"
        note = "Demand has surged sharply with little matching allocation increase."
    elif demand_surge_ratio >= 1.2:
        level = "medium"
        note = "Demand is running noticeably ahead of typical levels."

    return {"topic": "glp1_supply_shortage", "signal_level": level, "summary": note}
