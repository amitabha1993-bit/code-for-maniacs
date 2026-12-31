"""Tests for Jaccard Similarity."""
import unittest
from jaccard_similarity import *  # noqa: F401,F403


class TestJaccard(unittest.TestCase):
    def test_values(self):
        self.assertEqual(jaccard("a b c","a b c"),1.0)
        self.assertAlmostEqual(jaccard({1,2,3},{2,3,4}),0.5)
        self.assertGreater(dice("the cat sat","the cat ran"),0)
    def test_minhash_estimate(self):
        a=minhash_signature("the quick brown fox jumps over",k=128)
        b=minhash_signature("the quick brown fox jumps over",k=128)
        self.assertEqual(estimate_jaccard(a,b),1.0)
        c=minhash_signature("completely different words here now",k=128)
        self.assertLess(estimate_jaccard(a,c),0.5)


if __name__=="__main__":
    unittest.main()
