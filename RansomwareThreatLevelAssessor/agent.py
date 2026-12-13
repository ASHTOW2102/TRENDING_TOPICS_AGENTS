"""Assess ransomware threat level for a monitored network."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    ioc_matches = metrics.get("ioc_matches", 0)
    has_offline_backup = metrics.get("has_offline_backup", False)
    lateral_movement_detected = metrics.get("lateral_movement_detected", False)

    level = "low"
    note = "No meaningful ransomware indicators detected."

    if lateral_movement_detected and not has_offline_backup:
        level = "critical"
        note = "Lateral movement detected with no offline backup to fall back on."
    elif ioc_matches >= 3:
        level = "high"
        note = "Multiple ransomware indicators of compromise matched."
    elif ioc_matches >= 1:
        level = "medium"
        note = "At least one ransomware indicator of compromise matched."

    return {"topic": "ransomware_threat", "signal_level": level, "summary": note}
