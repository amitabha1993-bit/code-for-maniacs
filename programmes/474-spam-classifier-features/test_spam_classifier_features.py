"""Tests for Spam Classifier Features."""
import unittest
from spam_classifier_features import *  # noqa: F401,F403


class TestSpam(unittest.TestCase):
    def setUp(self):
        self.m=SpamClassifier().fit(
            ["win free cash prize now","claim your free bonus offer","urgent lottery winner click",
             "meeting at noon tomorrow","lunch with the team today","project report is ready"],
            ["spam","spam","spam","ham","ham","ham"])
    def test_predicts(self):
        self.assertEqual(self.m.predict(["free cash prize click","team meeting tomorrow"]),["spam","ham"])
    def test_features(self):
        f=spam_features("WIN FREE ₹5000!!! visit www.x.com")
        self.assertGreaterEqual(f["urls"],1); self.assertGreater(f["exclamations"],0)
        self.assertGreater(f["spam_word_hits"],0)


if __name__=="__main__":
    unittest.main()
