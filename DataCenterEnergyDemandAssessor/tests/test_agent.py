import unittest

from agent import assess


class TestDataCenterEnergyDemandAssessor(unittest.TestCase):
    def test_critical_large_gap(self):
        result = assess({"annual_demand_growth_rate": 0.5, "committed_capacity_growth_rate": 0.1})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_matched(self):
        result = assess({"annual_demand_growth_rate": 0.1, "committed_capacity_growth_rate": 0.1})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_moderate_gap(self):
        result = assess({"annual_demand_growth_rate": 0.3, "committed_capacity_growth_rate": 0.1})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
