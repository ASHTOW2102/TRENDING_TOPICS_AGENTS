import unittest

from agent import assess


class TestExtremeWeatherDisruptionAssessor(unittest.TestCase):
    def test_critical_severe_low_resilience(self):
        result = assess({"event_severity_index": 0.9, "site_resilience_rating": 0.2})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_calm(self):
        result = assess({"event_severity_index": 0.1})
        self.assertEqual(result["signal_level"], "low")

    def test_high_when_imminent(self):
        result = assess({"event_severity_index": 0.6, "hours_to_impact": 12})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
