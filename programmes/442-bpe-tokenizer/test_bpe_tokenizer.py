"""Tests for BPE Tokenizer."""
import unittest
from bpe_tokenizer import *  # noqa: F401,F403


class TestBPE(unittest.TestCase):
    def test_roundtrip(self):
        t=BPETokenizer().train("the cat sat on the mat the cat ran",80)
        self.assertEqual(t.decode(t.encode("the cat")), "the cat")
    def test_merges_learned(self):
        t=BPETokenizer().train("low lower lowest low lower low low",80)
        self.assertTrue(len(t.merges_)>0)
        self.assertLess(len(t.encode("low")),4)


if __name__=="__main__":
    unittest.main()
