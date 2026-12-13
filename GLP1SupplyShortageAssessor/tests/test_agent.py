import unittest

from agent import assess


class TestGLP1SupplyShortageAssessor(unittest.TestCase):
    def test_critical_low_stock_high_demand(self):
        result = assess({"weeks_of_stock": 0.5, "demand_surge_ratio": 1.8})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_stable(self):
        result = assess({"demand_surge_ratio": 1.0})
        self.assertEqual(result["signal_level"], "low")

    def test_high_surge_low_allocation(self):
        result = assess({"demand_surge_ratio": 1.6, "manufacturer_allocation_increase": 0.05})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
