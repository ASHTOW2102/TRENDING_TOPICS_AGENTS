import unittest

from agent import assess


class TestAIContentSlopDetectionAssessor(unittest.TestCase):
    def test_critical_low_originality(self):
        result = assess({"ai_generated_share": 0.9, "average_originality_score": 0.1})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_mostly_human(self):
        result = assess({"ai_generated_share": 0.05})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_velocity_spike(self):
        result = assess({"ai_generated_share": 0.6, "publishing_velocity_multiplier": 8})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
