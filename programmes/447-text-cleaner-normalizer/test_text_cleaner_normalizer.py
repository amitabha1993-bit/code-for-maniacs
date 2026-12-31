"""Tests for Text Cleaner Normalizer."""
import unittest
from text_cleaner_normalizer import *  # noqa: F401,F403


class TestClean(unittest.TestCase):
    def test_pipeline(self):
        out=clean_text("I can't visit https://x.com today!")
        self.assertEqual(out,"i cannot visit today!")
    def test_unicode_and_email(self):
        self.assertEqual(clean_text("Café mail a@b.com",remove_punct=True),"cafe mail")
    def test_digits_option(self):
        self.assertEqual(clean_text("room 101 is ready",remove_digits=True),"room is ready")


if __name__=="__main__":
    unittest.main()
