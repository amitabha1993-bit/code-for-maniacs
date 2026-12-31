"""Tests for Earth Pit Quantity Estimator."""
import unittest
from earth_pit_quantity import *  # noqa: F401,F403


class TestEarthPitQuantity(unittest.TestCase):
    def test_main(self):
        self.assertEqual(earth_pits(0.8,1.0)['pits_needed'],1)

    def test_edge(self):
        self.assertLessEqual(earth_pits(10,2.0)['achieved_ohm'],2.0)


if __name__ == "__main__":
    unittest.main()
