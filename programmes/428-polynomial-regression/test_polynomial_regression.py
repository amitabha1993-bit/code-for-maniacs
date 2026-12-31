"""Tests for Polynomial Regression."""
import unittest
from polynomial_regression import *  # noqa: F401,F403


class TestPoly(unittest.TestCase):
    def test_quadratic(self):
        m=PolynomialRegression(2).fit([0,1,2,3],[1,3,7,13])  # x^2+x+1
        self.assertAlmostEqual(m.predict([4])[0],21.0,places=6)
    def test_linear(self):
        m=PolynomialRegression(1).fit([0,1,2],[2,5,8])
        self.assertAlmostEqual(m.predict([10])[0],32.0,places=6)


if __name__=="__main__":
    unittest.main()
