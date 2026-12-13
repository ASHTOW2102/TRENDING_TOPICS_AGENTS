"""Assess whether a data center's resource demand is outpacing capacity commitments."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    demand_growth_rate = metrics.get("annual_demand_growth_rate", 0.0)
    committed_capacity_growth_rate = metrics.get("committed_capacity_growth_rate", 0.0)

    level = "low"
    note = "Committed capacity growth keeps pace with demand growth."

    gap = demand_growth_rate - committed_capacity_growth_rate
    if gap >= 0.3:
        level = "critical"
        note = "Demand growth is far outpacing committed capacity growth."
    elif gap >= 0.15:
        level = "high"
        note = "Demand growth is clearly outpacing committed capacity growth."
    elif gap >= 0.05:
        level = "medium"
        note = "Demand growth is modestly outpacing committed capacity growth."

    return {"topic": "data_center_energy_demand", "signal_level": level, "summary": note}
