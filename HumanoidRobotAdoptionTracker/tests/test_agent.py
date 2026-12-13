import unittest

from agent import assess


class TestHumanoidRobotAdoptionTracker(unittest.TestCase):
    def test_critical_incidents_no_zoning(self):
        result = assess({"recent_safety_incidents": 3, "has_safety_zoning": False})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_unstandardized(self):
        result = assess({"task_standardization_score": 0.1})
        self.assertEqual(result["signal_level"], "low")

    def test_high_when_ready(self):
        result = assess({"task_standardization_score": 0.8, "has_safety_zoning": True})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
