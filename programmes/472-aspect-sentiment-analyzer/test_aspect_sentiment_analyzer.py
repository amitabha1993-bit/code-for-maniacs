"""Tests for Aspect Sentiment Analyzer."""
import unittest
from aspect_sentiment_analyzer import *  # noqa: F401,F403


class TestAspect(unittest.TestCase):
    def test_opposite_aspects(self):
        r=aspect_sentiment("The food was tasty and fresh but the service was slow and rude",
                           ["food","service"])
        self.assertEqual(r["food"]["label"],"positive")
        self.assertEqual(r["service"]["label"],"negative")
    def test_missing_aspect(self):
        r=aspect_sentiment("great food",["price"])
        self.assertEqual(r["price"]["label"],"not mentioned"); self.assertEqual(r["price"]["mentions"],0)


if __name__=="__main__":
    unittest.main()
