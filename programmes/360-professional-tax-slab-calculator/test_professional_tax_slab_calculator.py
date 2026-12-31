"""Tests for 360 Professional Tax Slab Calculator (WB-style)."""
import unittest

from professional_tax_slab_calculator import professional_tax
class T(unittest.TestCase):
    def test_slabs(self):
        self.assertEqual(professional_tax(9000)["monthly_ptax"], 0)
        self.assertEqual(professional_tax(20000)["monthly_ptax"], 130)
    def test_top(self): self.assertEqual(professional_tax(100000)["annual_ptax"], 2400)


if __name__ == "__main__":
    unittest.main()
