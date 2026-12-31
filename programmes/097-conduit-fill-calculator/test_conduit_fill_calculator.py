"""Tests for Conduit Fill Calculator."""
import unittest
from conduit_fill_calculator import *  # noqa: F401,F403


class TestConduitFillCalculator(unittest.TestCase):
    def test_main(self):
        self.assertTrue(conduit_fill([5,5,5],25)['ok'])

    def test_edge(self):
        self.assertFalse(conduit_fill([10]*6,20)['ok'])


if __name__ == "__main__":
    unittest.main()
