import unittest

from agent import assess


class TestQuantumComputingBreakthroughTracker(unittest.TestCase):
    def test_critical_at_threat_scale(self):
        result = assess({"logical_qubits": 5000, "logical_error_rate": 1e-7})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_small(self):
        result = assess({"logical_qubits": 10})
        self.assertEqual(result["signal_level"], "low")

    def test_high_at_thousand_qubits(self):
        result = assess({"logical_qubits": 1200, "logical_error_rate": 1e-3})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
