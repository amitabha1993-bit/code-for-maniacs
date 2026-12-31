"""Tests for Solar String Sizing Calculator."""
import unittest
from solar_string_sizing import *  # noqa: F401,F403


class TestSolarStringSizing(unittest.TestCase):
    def test_main(self):
        r=string_size(40,33,1000,150,800); self.assertTrue(r['feasible'] and r['max_modules']>=20)

    def test_edge(self):
        with self.assertRaises(ValueError): string_size(0,33,1000,150,800)


if __name__ == "__main__":
    unittest.main()
