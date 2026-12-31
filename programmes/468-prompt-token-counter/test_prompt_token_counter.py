"""Tests for Prompt Token Counter."""
import unittest
from prompt_token_counter import *  # noqa: F401,F403


class TestTokenCounter(unittest.TestCase):
    def test_counts(self):
        self.assertGreater(count_tokens("Hello world"),0)
        self.assertGreater(count_tokens("internationalisation"),count_tokens("cat"))
    def test_trim_respects_budget(self):
        text=" ".join(["word"]*100)
        trimmed=trim_to_budget(text,10)
        self.assertLessEqual(count_tokens(trimmed),12); self.assertTrue(trimmed.endswith("..."))
    def test_budget_report(self):
        r=budget_report({"system":"be helpful","user":"hello there"},100)
        self.assertTrue(r["fits"]); self.assertEqual(r["total"],sum(r["parts"].values()))


if __name__=="__main__":
    unittest.main()
