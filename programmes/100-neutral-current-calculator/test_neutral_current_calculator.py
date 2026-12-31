"""Tests for Neutral Current Calculator."""
import unittest
from neutral_current_calculator import *  # noqa: F401,F403


class TestNeutralCurrentCalculator(unittest.TestCase):
    def test_main(self):
        self.assertAlmostEqual(neutral_current(100,100,100)['neutral_a'],0.0,places=1)

    def test_edge(self):
        self.assertAlmostEqual(neutral_current(100,0,0)['neutral_a'],100.0,places=1)


if __name__ == "__main__":
    unittest.main()
