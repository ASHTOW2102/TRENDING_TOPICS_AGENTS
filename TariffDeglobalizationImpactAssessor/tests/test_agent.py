import unittest

from agent import assess


class TestTariffDeglobalizationImpactAssessor(unittest.TestCase):
    def test_critical_high_exposure_no_reroute(self):
        result = assess({"new_tariff_rate_percent": 40, "import_cost_share": 0.6, "can_reroute_sourcing": False})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_minimal(self):
        result = assess({"new_tariff_rate_percent": 5, "import_cost_share": 0.1})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_notable_exposure(self):
        result = assess({"new_tariff_rate_percent": 20, "import_cost_share": 0.5, "can_reroute_sourcing": True})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
