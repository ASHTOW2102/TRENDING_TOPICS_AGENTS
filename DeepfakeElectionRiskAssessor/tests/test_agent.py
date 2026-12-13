import unittest

from agent import assess


class TestDeepfakeElectionRiskAssessor(unittest.TestCase):
    def test_critical_near_election(self):
        result = assess({"synthetic_media_score": 0.9, "days_to_election": 3})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_clean(self):
        result = assess({"synthetic_media_score": 0.05})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_wide_spread(self):
        result = assess({"synthetic_media_score": 0.65, "share_count": 50000})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
