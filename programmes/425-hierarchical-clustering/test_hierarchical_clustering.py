"""Tests for Hierarchical Clustering."""
import unittest
from hierarchical_clustering import *  # noqa: F401,F403


class TestHier(unittest.TestCase):
    def test_two_groups(self):
        labels=agglomerative([[0],[1],[50],[51]],2)
        self.assertEqual(labels[0],labels[1]); self.assertNotEqual(labels[0],labels[2])
    def test_history_length(self):
        self.assertEqual(len(merge_history([[0],[2],[9]])),2)
    def test_single_linkage_chain(self):
        labels=agglomerative([[0],[2],[4],[100]],2,linkage="single")
        self.assertEqual(labels[0],labels[2]); self.assertNotEqual(labels[0],labels[3])


if __name__=="__main__":
    unittest.main()
