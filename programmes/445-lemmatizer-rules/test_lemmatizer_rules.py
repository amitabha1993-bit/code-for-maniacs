"""Tests for Lemmatizer Rules."""
import unittest
from lemmatizer_rules import *  # noqa: F401,F403


class TestLemma(unittest.TestCase):
    def test_irregular(self):
        self.assertEqual(lemmatize("children"),"child"); self.assertEqual(lemmatize("went","v"),"go")
    def test_regular(self):
        self.assertEqual(lemmatize("studies"),"study"); self.assertEqual(lemmatize("boxes"),"box")
        self.assertEqual(lemmatize("running","v"),"run"); self.assertEqual(lemmatize("happiest","a"),"happy")


if __name__=="__main__":
    unittest.main()
