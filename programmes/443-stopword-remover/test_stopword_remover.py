"""Tests for Stopword Remover."""
import unittest
from stopword_remover import *  # noqa: F401,F403


class TestStop(unittest.TestCase):
    def test_english(self):
        self.assertEqual(remove_stopwords("the cat is on the mat"),"cat mat")
    def test_keep_and_extra(self):
        self.assertEqual(remove_stopwords("the cat sat",keep={"the"},extra={"sat"}),"the cat")
    def test_ratio_and_bangla(self):
        self.assertAlmostEqual(stopword_ratio("the cat"),0.5)
        self.assertEqual(remove_stopwords("আমি ভাত খাই এবং ঘুমাই",lang="bn"),"ভাত খাই ঘুমাই")


if __name__=="__main__":
    unittest.main()
