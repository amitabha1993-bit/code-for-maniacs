"""Tests for Collaborative Filtering Recommender."""
import unittest
from collaborative_filtering import *  # noqa: F401,F403


class TestCF(unittest.TestCase):
    RATINGS={"a":{"m1":5,"m2":3,"m3":4},"b":{"m1":5,"m2":3,"m3":4,"m4":5},
             "c":{"m1":1,"m2":5,"m4":1}}
    def test_similarity(self):
        cf=UserCF(self.RATINGS)
        self.assertGreater(cf.similarity("a","b"),cf.similarity("a","c"))
    def test_recommend_unseen_liked(self):
        cf=UserCF(self.RATINGS); recs=cf.recommend("a")
        self.assertEqual(recs[0][0],"m4"); self.assertGreater(recs[0][1],3.5)


if __name__=="__main__":
    unittest.main()
