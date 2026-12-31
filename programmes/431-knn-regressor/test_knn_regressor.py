"""Tests for KNN Regressor."""
import unittest
from knn_regressor import *  # noqa: F401,F403


class TestKNNR(unittest.TestCase):
    def test_one_neighbour(self):
        m=KNNRegressor(1).fit([[0],[10],[20]],[0,100,200])
        self.assertEqual(m.predict([[2],[18]]),[0,200])
    def test_exact_match_and_average(self):
        m=KNNRegressor(2,weighted=False).fit([[0],[2]],[10,20])
        self.assertEqual(m.predict([[0]]),[10]); self.assertAlmostEqual(m.predict([[1]])[0],15.0)


if __name__=="__main__":
    unittest.main()
