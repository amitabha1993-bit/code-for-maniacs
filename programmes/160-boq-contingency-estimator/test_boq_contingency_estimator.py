"""Tests for BOQ Contingency & Escalation Estimator."""
import unittest
from boq_contingency_estimator import *  # noqa: F401,F403


class TestBoqContingencyEstimator(unittest.TestCase):
    def test_main(self):
        r=project_cost(100000,0,0,0); self.assertEqual(r['grand_total'],100000.0)

    def test_edge(self):
        with self.assertRaises(ValueError): project_cost(0)


if __name__ == "__main__":
    unittest.main()
