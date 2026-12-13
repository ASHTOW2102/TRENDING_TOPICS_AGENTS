import unittest

from agent import assess


class TestRansomwareThreatLevelAssessor(unittest.TestCase):
    def test_critical_lateral_movement_no_backup(self):
        result = assess({"lateral_movement_detected": True, "has_offline_backup": False})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_clean(self):
        result = assess({"ioc_matches": 0})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_multiple_iocs(self):
        result = assess({"ioc_matches": 4})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
