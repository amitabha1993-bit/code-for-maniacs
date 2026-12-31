"""Tests for Cosine Similarity Text."""
import unittest
from cosine_similarity_text import *  # noqa: F401,F403


class TestCosine(unittest.TestCase):
    def test_vectors(self):
        self.assertAlmostEqual(cosine_similarity([1,0],[0,1]),0.0)
        self.assertAlmostEqual(cosine_similarity([1,1],[2,2]),1.0)
    def test_text_ranking(self):
        docs=["cats are cute animals","stock market fell today","cute cats sleep"]
        top=most_similar("cute cats",docs,top_n=2)
        self.assertIn(top[0][0],[0,2]); self.assertGreater(top[0][1],0)
    def test_pairwise_diagonal(self):
        m=pairwise_similarity(["a b","c d"]); self.assertEqual(m[0][0],1.0)


if __name__=="__main__":
    unittest.main()
