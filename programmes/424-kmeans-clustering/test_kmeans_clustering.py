"""Tests for K-Means Clustering."""
import unittest
from kmeans_clustering import *  # noqa: F401,F403


class TestKMeans(unittest.TestCase):
    def test_two_blobs(self):
        m=KMeans(2,seed=3).fit([[0,0],[0,1],[1,0],[10,10],[10,11],[11,10]])
        self.assertEqual(m.labels_[0],m.labels_[1]); self.assertNotEqual(m.labels_[0],m.labels_[3])
    def test_predict_nearest(self):
        m=KMeans(2,seed=3).fit([[0],[1],[100],[101]])
        self.assertEqual(m.predict([[0],[100]]),[m.labels_[0],m.labels_[2]])
    def test_inertia_small(self):
        m=KMeans(2,seed=3).fit([[0],[0],[10],[10]]); self.assertAlmostEqual(m.inertia_,0.0)


if __name__=="__main__":
    unittest.main()
