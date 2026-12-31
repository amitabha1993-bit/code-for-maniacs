"""Tests for Text Diff Tool."""
import unittest
from text_diff_tool import *  # noqa: F401,F403


class TestDiff(unittest.TestCase):
    def test_unified_diff(self):
        d=unified_diff("line one\nline two","line one\nline 2")
        self.assertIn("-line two",d); self.assertIn("+line 2",d)
    def test_word_diff_and_stats(self):
        stats=diff_stats("the cat sat","the dog sat down")
        self.assertEqual(stats["unchanged_words"],2)
        self.assertGreater(stats["added_words"],0)
        self.assertEqual(similarity_ratio("same","same"),1.0)


if __name__=="__main__":
    unittest.main()
