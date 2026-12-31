"""Tests for Lasso Coordinate Descent."""
import unittest
from lasso_coordinate_descent import *  # noqa: F401,F403


class TestLasso(unittest.TestCase):
    def test_finds_signal(self):
        X=[[float(i)] for i in range(20)]; y=[2.0*i+1 for i in range(20)]
        m=LassoRegression(0.001).fit(X,y); self.assertAlmostEqual(m.predict([[20]])[0],41.0,delta=1.0)
    def test_huge_alpha_zeroes(self):
        X=[[float(i),1.0] for i in range(10)]; y=[float(i) for i in range(10)]
        m=LassoRegression(1000).fit(X,y); self.assertTrue(all(abs(c)<1e-9 for c in m.coef_))


if __name__=="__main__":
    unittest.main()
