import unittest

from agent import assess


class TestCBDCAdoptionTracker(unittest.TestCase):
    def test_critical_near_national_scale(self):
        result = assess({"merchant_acceptance_percent": 75, "daily_active_users": 2_000_000})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_early(self):
        result = assess({"merchant_acceptance_percent": 2})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_significant_acceptance(self):
        result = assess({"merchant_acceptance_percent": 45, "daily_active_users": 10000})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
