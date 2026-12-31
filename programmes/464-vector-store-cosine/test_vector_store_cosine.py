"""Tests for Vector Store Cosine."""
import unittest
from vector_store_cosine import *  # noqa: F401,F403


class TestVectorStore(unittest.TestCase):
    def test_nearest_first(self):
        s=VectorStore().add("a",[1,0],"cat").add("b",[0,1],"dog").add("c",[0.7,0.7],"both")
        results=s.search([1,0],top_n=2)
        self.assertEqual(results[0]["id"],"a"); self.assertAlmostEqual(results[0]["score"],1.0)
    def test_metadata_filter_and_delete(self):
        s=VectorStore()
        s.add_many([{"id":"1","vector":[1,0],"metadata":{"lang":"en"}},
                    {"id":"2","vector":[1,0],"metadata":{"lang":"bn"}}])
        self.assertEqual([r["id"] for r in s.search([1,0],metadata_filter={"lang":"bn"})],["2"])
        self.assertTrue(s.delete("1")); self.assertEqual(len(s),1)


if __name__=="__main__":
    unittest.main()
