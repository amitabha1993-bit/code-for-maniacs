"""Tests for Language Detector N-gram."""
import unittest
from language_detector_ngram import *  # noqa: F401,F403


class TestLang(unittest.TestCase):
    def setUp(self):
        self.d=LanguageDetector()
        self.d.train("en","the quick brown fox jumps over the lazy dog and runs to the house in the morning")
        self.d.train("es","el zorro marron rapido salta sobre el perro perezoso y corre a la casa en la manana")
        self.d.train("fr","le renard brun rapide saute par dessus le chien paresseux et court vers la maison le matin")
    def test_detects_english(self):
        self.assertEqual(self.d.detect("the dog and the fox run in the morning")[0],"en")
    def test_detects_spanish(self):
        self.assertEqual(self.d.detect("el perro y el zorro corren en la manana")[0],"es")


if __name__=="__main__":
    unittest.main()
