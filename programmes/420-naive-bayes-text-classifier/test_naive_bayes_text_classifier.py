"""Tests for Naive Bayes Text Classifier."""
import unittest
from naive_bayes_text_classifier import *  # noqa: F401,F403


class TestNB(unittest.TestCase):
    def setUp(self):
        self.m=MultinomialNB().fit(["good nice film","bad awful film","good great","bad poor"],["pos","neg","pos","neg"])
    def test_predicts(self): self.assertEqual(self.m.predict(["good film","awful poor"]),["pos","neg"])
    def test_unseen_word_ignored(self): self.assertEqual(self.m.predict(["zzz good"]),["pos"])
    def test_log_proba_order(self):
        p=self.m.predict_log_proba("great nice"); self.assertGreater(p["pos"],p["neg"])


if __name__=="__main__":
    unittest.main()
