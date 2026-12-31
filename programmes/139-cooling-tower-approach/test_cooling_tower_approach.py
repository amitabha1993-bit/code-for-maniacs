"""Tests for Cooling Tower Approach & Range."""
import unittest
from cooling_tower_approach import *  # noqa: F401,F403


class TestCoolingTowerApproach(unittest.TestCase):
    def test_main(self):
        r=cooling_tower(40,35,30); self.assertEqual(r['range_c'],5)

    def test_edge(self):
        with self.assertRaises(ValueError): cooling_tower(30,35,28)


if __name__ == "__main__":
    unittest.main()
