"""Tests for TextRank Summarizer."""
import unittest
from textrank_summarizer import *  # noqa: F401,F403


class TestTextRank(unittest.TestCase):
    TEXT=("Cats are small animals. Dogs are loyal animals. Cats sleep all day. "
          "Quantum computers use qubits. Animals need food and care daily.")
    def test_returns_requested_count_in_order(self):
        out=summarize(self.TEXT,2); self.assertEqual(len(out),2)
        idx=[self.TEXT.index(s) for s in out]; self.assertEqual(idx,sorted(idx))
    def test_short_text_returned_whole(self):
        self.assertEqual(summarize("One sentence only.",3),["One sentence only."])
    def test_central_topic_wins(self):
        out=summarize(self.TEXT,2)
        self.assertTrue(any("animal" in s.lower() or "cat" in s.lower() for s in out))


if __name__=="__main__":
    unittest.main()
