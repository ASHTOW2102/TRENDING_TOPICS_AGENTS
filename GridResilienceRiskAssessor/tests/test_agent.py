import unittest

from agent import assess


class TestGridResilienceRiskAssessor(unittest.TestCase):
    def test_critical_thin_margin_sharp_increase(self):
        result = assess({"reserve_margin_percent": 3, "forecast_peak_increase_percent": 15})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_comfortable(self):
        result = assess({"reserve_margin_percent": 25, "forecast_peak_increase_percent": 1})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_thin_margin(self):
        result = assess({"reserve_margin_percent": 7, "forecast_peak_increase_percent": 2})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
