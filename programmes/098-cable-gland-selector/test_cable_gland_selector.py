"""Tests for Cable Gland Selector."""
import unittest
from cable_gland_selector import *  # noqa: F401,F403


class TestCableGlandSelector(unittest.TestCase):
    def test_main(self):
        self.assertEqual(select_gland(15)['gland'],'M20')

    def test_edge(self):
        with self.assertRaises(ValueError): select_gland(100)


if __name__ == "__main__":
    unittest.main()
