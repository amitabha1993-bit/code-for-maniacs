"""Tests for Transformer Oil Test Checker."""
import unittest
from transformer_oil_test_checker import *  # noqa: F401,F403


class TestTransformerOilTestChecker(unittest.TestCase):
    def test_main(self):
        self.assertTrue(oil_check(60,10,0.05)['healthy'])

    def test_edge(self):
        self.assertFalse(oil_check(30,40,0.3)['healthy'])


if __name__ == "__main__":
    unittest.main()
