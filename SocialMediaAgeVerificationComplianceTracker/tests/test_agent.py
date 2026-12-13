import unittest

from agent import assess


class TestSocialMediaAgeVerificationComplianceTracker(unittest.TestCase):
    def test_critical_large_gap_imminent_enforcement(self):
        result = assess({"jurisdictions_required": 10, "jurisdictions_compliant": 2, "days_to_enforcement": 15})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_fully_compliant(self):
        result = assess({"jurisdictions_required": 10, "jurisdictions_compliant": 10})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_large_gap_no_deadline(self):
        result = assess({"jurisdictions_required": 10, "jurisdictions_compliant": 3})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
