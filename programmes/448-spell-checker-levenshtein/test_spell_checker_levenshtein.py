"""Tests for Spell Checker."""
import unittest
from spell_checker_levenshtein import *  # noqa: F401,F403


class TestSpell(unittest.TestCase):
    def test_suggests_close(self):
        sc=SpellChecker({"hello":10,"world":5,"help":3})
        self.assertEqual(sc.correct("helo"),"hello")
    def test_known_word_unchanged(self):
        sc=SpellChecker(["cat","dog"]); self.assertEqual(sc.suggest("cat"),[("cat",0)])
    def test_correct_text(self):
        sc=SpellChecker({"the":9,"cat":5,"sat":4})
        self.assertEqual(sc.correct_text("the kat sat"),"the cat sat")


if __name__=="__main__":
    unittest.main()
