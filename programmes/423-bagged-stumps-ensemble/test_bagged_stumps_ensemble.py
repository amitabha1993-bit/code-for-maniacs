"""Tests for Bagged Stumps Ensemble."""
import unittest
from bagged_stumps_ensemble import *  # noqa: F401,F403


class TestBagged(unittest.TestCase):
    def test_learns_threshold(self):
        X=[[i] for i in range(20)]; y=[0]*10+[1]*10
        self.assertEqual(BaggedStumps(seed=1).fit(X,y).predict([[0],[19]]),[0,1])
    def test_deterministic(self):
        X=[[i,i%2] for i in range(12)]; y=[0]*6+[1]*6
        a=BaggedStumps(seed=7).fit(X,y).predict(X); b=BaggedStumps(seed=7).fit(X,y).predict(X)
        self.assertEqual(a,b)


if __name__=="__main__":
    unittest.main()
