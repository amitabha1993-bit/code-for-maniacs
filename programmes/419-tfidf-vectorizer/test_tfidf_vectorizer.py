"""Tests for TF-IDF Vectorizer."""
import unittest
from tfidf_vectorizer import *  # noqa: F401,F403


class TestTfidf(unittest.TestCase):
    def test_vocab_and_shape(self):
        v=TfidfVectorizer(); rows=v.fit_transform(["cat sat","dog sat"])
        self.assertEqual(sorted(v.vocabulary_),["cat","dog","sat"]); self.assertEqual(len(rows[0]),3)
    def test_rare_term_weighs_more(self):
        v=TfidfVectorizer(); rows=v.fit_transform(["cat sat","dog sat"])
        self.assertGreater(rows[0][v.vocabulary_["cat"]], rows[0][v.vocabulary_["sat"]])
    def test_unit_norm_and_unseen(self):
        v=TfidfVectorizer().fit(["a b","b c"]); row=v.transform(["a zzz"])[0]
        self.assertAlmostEqual(sum(x*x for x in row),1.0,places=6)


if __name__=="__main__":
    unittest.main()
