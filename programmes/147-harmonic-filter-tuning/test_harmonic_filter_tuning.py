"""Tests for Harmonic Filter Tuning Calculator."""
import unittest
from harmonic_filter_tuning import *  # noqa: F401,F403


class TestHarmonicFilterTuning(unittest.TestCase):
    def test_main(self):
        r=filter_tuning(50,tune_order=4.7); self.assertAlmostEqual(r['reactor_percent'],4.53,places=1)

    def test_edge(self):
        with self.assertRaises(ValueError): filter_tuning(0)


if __name__ == "__main__":
    unittest.main()
