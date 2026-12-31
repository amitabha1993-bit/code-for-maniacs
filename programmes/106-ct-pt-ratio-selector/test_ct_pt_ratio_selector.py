"""Tests for CT / PT Ratio Selector."""
import unittest
from ct_pt_ratio_selector import *  # noqa: F401,F403


class TestCtPtRatioSelector(unittest.TestCase):
    def test_main(self):
        self.assertEqual(select_ct_pt(80)['ct_primary_a'],100)

    def test_edge(self):
        with self.assertRaises(ValueError): select_ct_pt(-5)


if __name__ == "__main__":
    unittest.main()
