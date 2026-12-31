"""Tests for RAG Context Builder."""
import unittest
from rag_context_builder import *  # noqa: F401,F403


class TestRAGContext(unittest.TestCase):
    def test_dedupes_and_cites(self):
        chunks=[{"text":"Alpha fact.","source":"a","score":0.9},
                {"text":"Alpha fact.","source":"a","score":0.8},
                {"text":"Beta fact.","source":"b","score":0.7}]
        out=build_context(chunks)
        self.assertEqual(len(out["citations"]),2); self.assertIn("[1] (a)",out["context"])
    def test_budget_respected(self):
        chunks=[{"text":"x "*500,"source":"a","score":1},{"text":"y "*500,"source":"b","score":0.5}]
        out=build_context(chunks,max_chars=300)
        self.assertLessEqual(len(out["context"]),320)
    def test_prompt_contains_question(self):
        out=build_rag_prompt("Why?",["Because reasons."])
        self.assertIn("Question: Why?",out["prompt"])


if __name__=="__main__":
    unittest.main()
