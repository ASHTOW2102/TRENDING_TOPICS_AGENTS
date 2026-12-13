import unittest

from agent import assess


class TestAIRegulationComplianceTracker(unittest.TestCase):
    def test_critical_missing_conformity_assessment(self):
        result = assess({"risk_tier": "high", "has_conformity_assessment": False})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_minimal_risk(self):
        result = assess({"risk_tier": "minimal"})
        self.assertEqual(result["signal_level"], "low")

    def test_high_when_deadline_close(self):
        result = assess({"risk_tier": "high", "has_conformity_assessment": True, "days_to_deadline": 10})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
