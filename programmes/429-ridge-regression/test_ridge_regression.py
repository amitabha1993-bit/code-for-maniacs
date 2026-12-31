"""Tests for Ridge Regression."""
import unittest
from ridge_regression import *  # noqa: F401,F403


class TestRidge(unittest.TestCase):
    def test_recovers_line_small_alpha(self):
        m=RidgeRegression(1e-6).fit([[0],[1],[2],[3]],[1,3,5,7])
        self.assertAlmostEqual(m.predict([[4]])[0],9.0,places=3)
    def test_large_alpha_shrinks(self):
        X=[[float(i)] for i in range(10)]; y=[2*i for i in range(10)]
        small=RidgeRegression(0.01).fit(X,y); big=RidgeRegression(1000).fit(X,y)
        self.assertLess(abs(big.coef_[0]),abs(small.coef_[0]))


if __name__=="__main__":
    unittest.main()
