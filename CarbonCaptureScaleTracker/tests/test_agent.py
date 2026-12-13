import unittest

from agent import assess


class TestCarbonCaptureScaleTracker(unittest.TestCase):
    def test_critical_far_behind(self):
        result = assess({"target_tons_per_year": 1_000_000, "actual_tons_per_year": 100_000})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_on_track(self):
        result = assess({"target_tons_per_year": 1_000_000, "actual_tons_per_year": 950_000})
        self.assertEqual(result["signal_level"], "low")

    def test_high_when_significantly_behind(self):
        result = assess({"target_tons_per_year": 1_000_000, "actual_tons_per_year": 550_000})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
