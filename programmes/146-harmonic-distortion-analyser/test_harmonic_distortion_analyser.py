"""Tests for Harmonic Distortion Analyser."""
import unittest
from harmonic_distortion_analyser import *  # noqa: F401,F403


class TestHarmonicDistortionAnalyser(unittest.TestCase):
    def test_main(self):
        r=harmonic_analysis(100,{5:0}); self.assertEqual(r['thd_percent'],0.0)

    def test_edge(self):
        self.assertGreater(harmonic_analysis(100,{5:30})['thd_percent'],25)


if __name__ == "__main__":
    unittest.main()
