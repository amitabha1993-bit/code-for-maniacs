"""Tests for ROC AUC Calculator."""
import unittest
from roc_auc_calculator import *  # noqa: F401,F403


class TestROC(unittest.TestCase):
    def test_perfect_and_random(self):
        self.assertAlmostEqual(roc_auc([0,0,1,1],[0.1,0.2,0.8,0.9]),1.0)
        self.assertAlmostEqual(roc_auc([0,1],[0.5,0.5]),0.5)
    def test_known_value_and_curve(self):
        self.assertAlmostEqual(roc_auc([0,0,1,1],[0.1,0.4,0.35,0.8]),0.75)
        pts=roc_curve([0,1],[0.2,0.9]); self.assertEqual(pts[0][:2],(0.0,0.0)); self.assertEqual(pts[-1][:2],(1.0,1.0))


if __name__=="__main__":
    unittest.main()
