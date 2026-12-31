"""Tests for Lumen Method Room Lighting."""
import unittest
from lumen_method_room import *  # noqa: F401,F403


class TestLumenMethodRoom(unittest.TestCase):
    def test_main(self):
        r=lumen_method(100,500,5000,uf=1.0,mf=1.0); self.assertEqual(r['fixtures_needed'],10)

    def test_edge(self):
        with self.assertRaises(ValueError): lumen_method(0,300,3600)


if __name__ == "__main__":
    unittest.main()
