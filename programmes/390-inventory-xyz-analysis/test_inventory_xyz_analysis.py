"""Tests for 390 Inventory XYZ Demand Variability Analysis."""
import unittest

from inventory_xyz_analysis import xyz_analysis
class T(unittest.TestCase):
    def test_stable_vs_erratic(self):
        r = {x["name"]:x for x in xyz_analysis({"stable":[100,102,98,101],"erratic":[0,200,0,300]})}
        self.assertEqual(r["stable"]["class"], "X"); self.assertEqual(r["erratic"]["class"], "Z")
    def test_too_few_periods(self):
        with self.assertRaises(ValueError): xyz_analysis({"a":[10]})


if __name__ == "__main__":
    unittest.main()
