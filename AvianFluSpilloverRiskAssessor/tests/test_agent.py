import unittest

from agent import assess


class TestAvianFluSpilloverRiskAssessor(unittest.TestCase):
    def test_critical_confirmed_spread_low_stockpile(self):
        result = assess({"mammal_to_mammal_cases": 8, "vaccine_stockpile_coverage_percent": 5})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_none_detected(self):
        result = assess({"mammal_to_mammal_cases": 0})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_one_confirmed_case(self):
        result = assess({"mammal_to_mammal_cases": 1, "vaccine_stockpile_coverage_percent": 50})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
