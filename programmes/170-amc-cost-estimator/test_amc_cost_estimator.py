"""Tests for AMC Cost Estimator."""
import unittest
from amc_cost_estimator import *  # noqa: F401,F403


class TestAmcCostEstimator(unittest.TestCase):
    def test_main(self):
        r=amc_cost([('x',2,10000)],visits_per_year=2,visit_charge=1000); self.assertEqual(r['annual_total'],22000)

    def test_edge(self):
        with self.assertRaises(ValueError): amc_cost([])


if __name__ == "__main__":
    unittest.main()
