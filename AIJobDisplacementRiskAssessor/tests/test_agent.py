import unittest

from agent import assess


class TestAIJobDisplacementRiskAssessor(unittest.TestCase):
    def test_critical_high_exposure_no_reskilling(self):
        result = assess({"automatable_task_share": 0.8, "reskilling_investment_score": 0.05})
        self.assertEqual(result["signal_level"], "critical")

    def test_low_when_manual(self):
        result = assess({"automatable_task_share": 0.05})
        self.assertEqual(result["signal_level"], "low")

    def test_high_with_majority_automatable(self):
        result = assess({"automatable_task_share": 0.6, "reskilling_investment_score": 0.5})
        self.assertEqual(result["signal_level"], "high")


if __name__ == "__main__":
    unittest.main()
