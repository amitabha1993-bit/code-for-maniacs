"""Tests for Emotion Classifier Lexicon."""
import unittest
from emotion_classifier_lexicon import *  # noqa: F401,F403


class TestEmotion(unittest.TestCase):
    def test_dominant_emotions(self):
        self.assertEqual(classify_emotion("I am happy and excited")["dominant"],"joy")
        self.assertEqual(classify_emotion("I am scared and worried")["dominant"],"fear")
        self.assertEqual(classify_emotion("furious and angry")["dominant"],"anger")
    def test_neutral_and_distribution(self):
        r=classify_emotion("the meeting is at noon")
        self.assertEqual(r["dominant"],"neutral")
        r2=classify_emotion("happy but sad")
        self.assertAlmostEqual(sum(r2["distribution"].values()),1.0,places=3)


if __name__=="__main__":
    unittest.main()
