import unittest

from agent import assess


class TestEVBatterySupplyChainAssessor(unittest.TestCase):
    def test_critical_single_source_no_recycling(self):
        result = assess({"single_source_share": 0.9, "recycled_material_share": 0.02})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_diversified(self):
        result = assess({"single_source_share": 0.1})
        self.assertEqual(result["signal_level"], "low")

    def test_high_majority_single_source(self):
        result = assess({"single_source_share": 0.65, "recycled_material_share": 0.3})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
