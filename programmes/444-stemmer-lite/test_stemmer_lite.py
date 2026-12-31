"""Tests for Stemmer Lite."""
import unittest
from stemmer_lite import *  # noqa: F401,F403


class TestStem(unittest.TestCase):
    def test_common_forms(self):
        self.assertEqual(stem("running"),"run"); self.assertEqual(stem("cats"),"cat")
        self.assertEqual(stem("studies"),"studi")
    def test_short_words_kept(self):
        self.assertEqual(stem("is"),"is"); self.assertEqual(stem("run"),"run")
    def test_text(self): self.assertIn("cat",stem_text("The cats are running"))


if __name__=="__main__":
    unittest.main()
