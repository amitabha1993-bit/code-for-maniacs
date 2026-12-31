"""Tests for Fuzzy String Matcher."""
import unittest
from fuzzy_string_matcher import *  # noqa: F401,F403


class TestFuzzy(unittest.TestCase):
    def test_identical_and_order(self):
        self.assertEqual(ratio("Kolkata","kolkata"),100.0)
        self.assertEqual(token_sort_ratio("new york city","city york new"),100.0)
    def test_partial_and_best(self):
        self.assertEqual(partial_ratio("cat","the cat sat"),100.0)
        choice,score=best_match("kolkatta",["Delhi","Kolkata","Mumbai"])
        self.assertEqual(choice,"Kolkata"); self.assertGreater(score,80)
    def test_token_set(self):
        self.assertGreater(token_set_ratio("amitabha chakraborty","chakraborty amitabha extra"),70)


if __name__=="__main__":
    unittest.main()
