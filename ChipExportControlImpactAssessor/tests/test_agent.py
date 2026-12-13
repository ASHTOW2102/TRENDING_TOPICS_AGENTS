import unittest

from agent import assess


class TestChipExportControlImpactAssessor(unittest.TestCase):
    def test_critical_with_no_alternate(self):
        result = assess({"restricted_origin_share": 0.8, "has_alternate_supplier": False})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_diversified(self):
        result = assess({"restricted_origin_share": 0.05})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_low_buffer(self):
        result = assess({"restricted_origin_share": 0.5, "buffer_stock_months": 1})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
