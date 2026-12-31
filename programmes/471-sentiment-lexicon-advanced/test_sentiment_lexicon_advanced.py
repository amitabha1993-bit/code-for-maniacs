"""Tests for Sentiment Lexicon Advanced."""
import unittest
from sentiment_lexicon_advanced import *  # noqa: F401,F403


class TestSentimentAdv(unittest.TestCase):
    def test_negation_flips(self):
        self.assertEqual(analyze_sentiment("this is good")["label"],"positive")
        self.assertEqual(analyze_sentiment("this is not good")["label"],"negative")
    def test_intensifier_scales(self):
        plain=analyze_sentiment("good")["score"]
        strong=analyze_sentiment("extremely good")["score"]
        self.assertGreater(strong,plain)
    def test_neutral_and_emoji(self):
        self.assertEqual(analyze_sentiment("the table is wooden")["label"],"neutral")
        self.assertEqual(analyze_sentiment("great day :)")["label"],"positive")


if __name__=="__main__":
    unittest.main()
