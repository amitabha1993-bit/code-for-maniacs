"""Tests for DBSCAN Clustering."""
import unittest
from dbscan_clustering import *  # noqa: F401,F403


class TestDBSCAN(unittest.TestCase):
    def test_cluster_and_noise(self):
        labels=dbscan([[0,0],[0,1],[1,0],[1,1],[50,50]],eps=2,min_samples=3)
        self.assertEqual(len(set(labels[:4])),1); self.assertEqual(labels[4],-1)
    def test_two_clusters(self):
        labels=dbscan([[0],[0.5],[1],[100],[100.5],[101]],eps=1,min_samples=2)
        self.assertNotEqual(labels[0],labels[3]); self.assertGreaterEqual(labels[0],0)


if __name__=="__main__":
    unittest.main()
