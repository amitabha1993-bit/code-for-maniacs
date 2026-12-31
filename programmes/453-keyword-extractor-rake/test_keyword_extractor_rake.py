"""Tests for Keyword Extractor RAKE."""
import unittest
from keyword_extractor_rake import *  # noqa: F401,F403


class TestRake(unittest.TestCase):
    def test_extracts_phrases(self):
        kws=extract_keywords("Solar panels generate clean energy. Solar energy reduces electricity bills.",5)
        phrases=[p for p,_ in kws]
        self.assertTrue(any("solar" in p for p in phrases))
    def test_scores_descending(self):
        kws=extract_keywords("Cats sleep. Dogs bark loudly at night. Cats and dogs play.",10)
        scores=[s for _,s in kws]; self.assertEqual(scores,sorted(scores,reverse=True))


if __name__=="__main__":
    unittest.main()
