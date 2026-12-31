"""Tests for Content Based Recommender."""
import unittest
from content_based_recommender import *  # noqa: F401,F403


class TestContentRec(unittest.TestCase):
    def setUp(self):
        self.r=ContentRecommender({"a":"space rocket planet stars","b":"space station orbit planet",
                                   "c":"cooking recipe kitchen food","d":"baking bread kitchen recipe"})
    def test_recommends_similar_topic(self):
        recs=self.r.recommend(["a"],n=2)
        self.assertEqual(recs[0][0],"b")
    def test_excludes_liked(self):
        ids=[i for i,_ in self.r.recommend(["c"],n=3)]
        self.assertNotIn("c",ids); self.assertEqual(ids[0],"d")


if __name__=="__main__":
    unittest.main()
