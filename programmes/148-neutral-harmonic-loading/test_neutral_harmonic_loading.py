"""Tests for Neutral Harmonic Loading Checker."""
import unittest
from neutral_harmonic_loading import *  # noqa: F401,F403


class TestNeutralHarmonicLoading(unittest.TestCase):
    def test_main(self):
        r=neutral_loading(100,10); self.assertAlmostEqual(r['neutral_triplen_a'],30.0)

    def test_edge(self):
        self.assertTrue(neutral_loading(100,50)['oversize_neutral'])


if __name__ == "__main__":
    unittest.main()
