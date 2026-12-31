"""Tests for N-gram Generator."""
import unittest
from ngram_generator import *  # noqa: F401,F403


class TestNgram(unittest.TestCase):
    def test_bigrams(self):
        self.assertEqual(ngrams("the cat sat",2),[("the","cat"),("cat","sat")])
        self.assertEqual(ngrams("one",2),[])
    def test_char_and_skip(self):
        self.assertEqual(char_ngrams("cats",2),["ca","at","ts"])
        self.assertIn(("a","c"),skip_grams("a b c",2,k=1))
    def test_frequencies(self):
        self.assertEqual(ngram_frequencies("a b a b",2)[0],(("a","b"),2))


if __name__=="__main__":
    unittest.main()
