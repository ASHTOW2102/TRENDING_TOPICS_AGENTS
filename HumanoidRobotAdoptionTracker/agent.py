"""Assess readiness for humanoid-robot deployment on a factory floor."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    task_standardization = metrics.get("task_standardization_score", 0.0)
    recent_safety_incidents = metrics.get("recent_safety_incidents", 0)
    has_safety_zoning = metrics.get("has_safety_zoning", False)

    level = "low"
    note = "Deployment readiness signal is low; more standardization needed."

    if recent_safety_incidents >= 2 and not has_safety_zoning:
        level = "critical"
        note = "Repeated safety incidents with no safety zoning in place."
    elif task_standardization >= 0.7 and has_safety_zoning:
        level = "high"
        note = "Tasks are highly standardized and safety zoning is in place; good deployment signal."
    elif task_standardization >= 0.4:
        level = "medium"
        note = "Tasks are partially standardized; deployment is plausible with care."

    return {"topic": "humanoid_robot_adoption", "signal_level": level, "summary": note}
