"""Tests for Semantic Cache."""
import unittest
from semantic_cache import *  # noqa: F401,F403


class TestSemanticCache(unittest.TestCase):
    def test_near_duplicate_hit(self):
        c=SemanticCache(threshold=0.7)
        c.put("how to reset my password","Use settings",now=1000)
        hit=c.get("how do I reset my password",now=1001)
        self.assertIsNotNone(hit); self.assertEqual(hit["answer"],"Use settings")
    def test_miss_and_ttl_expiry(self):
        c=SemanticCache(threshold=0.9,ttl_seconds=60)
        c.put("what is the capital of France","Paris",now=1000)
        self.assertIsNone(c.get("best pizza recipe ever",now=1001))
        self.assertIsNone(c.get("what is the capital of France",now=2000))
        self.assertEqual(c.stats()["misses"],2)


if __name__=="__main__":
    unittest.main()
