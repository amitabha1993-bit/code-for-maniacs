"""Tests for BOQ Labour Estimator."""
import unittest
from boq_labour_estimator import *  # noqa: F401,F403


class TestBoqLabourEstimator(unittest.TestCase):
    def test_main(self):
        r=labour_boq([('x',100,50)],wage_per_day=1000); self.assertEqual(r['total_cost'],2000.0)

    def test_edge(self):
        with self.assertRaises(ValueError): labour_boq([('x',10,0)])


if __name__ == "__main__":
    unittest.main()
