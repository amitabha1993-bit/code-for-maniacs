"""Tests for BM25 Retriever."""
import unittest
from bm25_retriever import *  # noqa: F401,F403


class TestBM25(unittest.TestCase):
    def setUp(self):
        self.r=BM25Retriever().fit(["the cat sat on mat","the dogs bark loudly at night","cat cat cat play"])
    def test_ranks_relevant_first(self):
        results=self.r.search("cat")
        self.assertEqual(results[0][0],2); self.assertNotIn(1,[i for i,_ in results])
    def test_no_match_empty(self):
        self.assertEqual(self.r.search("zebra"),[])
    def test_rare_term_scores_higher(self):
        self.assertGreater(self.r.score("loudly",1),self.r.score("the",0))


if __name__=="__main__":
    unittest.main()
