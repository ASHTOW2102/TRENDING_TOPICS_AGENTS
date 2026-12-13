"""Assess a job role's exposure to AI-driven displacement."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    automatable_task_share = metrics.get("automatable_task_share", 0.0)
    reskilling_investment = metrics.get("reskilling_investment_score", 0.0)

    level = "low"
    note = "Role has low automatable-task exposure."

    if automatable_task_share >= 0.7 and reskilling_investment < 0.2:
        level = "critical"
        note = "Role is highly automatable with almost no reskilling investment behind it."
    elif automatable_task_share >= 0.5:
        level = "high"
        note = "Over half of the role's tasks are automatable."
    elif automatable_task_share >= 0.25:
        level = "medium"
        note = "A meaningful share of the role's tasks are automatable."

    return {"topic": "ai_job_displacement", "signal_level": level, "summary": note}
