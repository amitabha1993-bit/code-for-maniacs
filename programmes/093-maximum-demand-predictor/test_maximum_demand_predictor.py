"""Tests for Maximum Demand Predictor."""
import unittest
from maximum_demand_predictor import *  # noqa: F401,F403


class TestMaximumDemandPredictor(unittest.TestCase):
    def test_main(self):
        r=predict_md([100,100,100,100]); self.assertEqual(r['md_kw'],100.0)

    def test_edge(self):
        with self.assertRaises(ValueError): predict_md([100])


if __name__ == "__main__":
    unittest.main()
