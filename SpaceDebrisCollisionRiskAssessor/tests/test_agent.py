import unittest

from agent import assess


class TestSpaceDebrisCollisionRiskAssessor(unittest.TestCase):
    def test_critical_high_conjunctions_low_fuel(self):
        result = assess({"conjunction_events_per_week": 15, "maneuver_fuel_percent": 10})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_quiet(self):
        result = assess({"conjunction_events_per_week": 1})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_frequent_conjunctions(self):
        result = assess({"conjunction_events_per_week": 12, "maneuver_fuel_percent": 80})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
