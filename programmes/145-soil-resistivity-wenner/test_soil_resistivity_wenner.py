"""Tests for Soil Resistivity (Wenner Method)."""
import unittest
from soil_resistivity_wenner import *  # noqa: F401,F403


class TestSoilResistivityWenner(unittest.TestCase):
    def test_main(self):
        r=wenner(1,[15.915]); self.assertAlmostEqual(r['average_ohm_m'],100.0,places=0)

    def test_edge(self):
        with self.assertRaises(ValueError): wenner(2,[])


if __name__ == "__main__":
    unittest.main()
