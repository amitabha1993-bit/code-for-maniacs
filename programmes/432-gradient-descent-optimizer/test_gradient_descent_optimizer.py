"""Tests for Gradient Descent Optimizer."""
import unittest
from gradient_descent_optimizer import *  # noqa: F401,F403


class TestGD(unittest.TestCase):
    def test_quadratic_minimum(self):
        x,_=gradient_descent(lambda v:[2*v[0],2*v[1]],[3.0,-4.0],lr=0.1)
        self.assertAlmostEqual(x[0],0.0,delta=0.01); self.assertAlmostEqual(x[1],0.0,delta=0.01)
    def test_adam_shifted(self):
        x,h=adam(lambda v:[2*(v[0]-3)],[0.0],steps=300)
        self.assertAlmostEqual(x[0],3.0,delta=0.05); self.assertEqual(len(h),300)


if __name__=="__main__":
    unittest.main()
