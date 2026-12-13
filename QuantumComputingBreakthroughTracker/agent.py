"""Assess how close a quantum-computing result is to a cryptographic threat."""
from typing import Any


def assess(metrics: dict[str, Any]) -> dict[str, str]:
    logical_qubits = metrics.get("logical_qubits", 0)
    logical_error_rate = metrics.get("logical_error_rate", 1.0)

    level = "low"
    note = "Result is far from posing a cryptographic threat."

    if logical_qubits >= 4000 and logical_error_rate <= 1e-6:
        level = "critical"
        note = "Logical qubit count and error rate are in range to threaten RSA-class cryptography."
    elif logical_qubits >= 1000:
        level = "high"
        note = "Logical qubit count is in a regime worth close monitoring."
    elif logical_qubits >= 100:
        level = "medium"
        note = "Logical qubit count is climbing but still well short of threat scale."

    return {"topic": "quantum_computing_breakthrough", "signal_level": level, "summary": note}
