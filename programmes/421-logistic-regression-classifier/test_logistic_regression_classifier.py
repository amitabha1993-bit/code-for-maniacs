"""Tests for Logistic Regression Classifier."""
import unittest
from logistic_regression_classifier import *  # noqa: F401,F403


class TestLR(unittest.TestCase):
    def test_separable(self):
        m=LogisticRegression().fit([[0],[1],[2],[8],[9],[10]],[0,0,0,1,1,1])
        self.assertEqual(m.predict([[0.5],[9.5]]),[0,1])
    def test_proba_range_and_order(self):
        m=LogisticRegression().fit([[0,0],[0,1],[5,5],[6,5]],[0,0,1,1])
        p=m.predict_proba([[0,0],[6,6]]); self.assertTrue(all(0<=x<=1 for x in p)); self.assertLess(p[0],p[1])


if __name__=="__main__":
    unittest.main()
