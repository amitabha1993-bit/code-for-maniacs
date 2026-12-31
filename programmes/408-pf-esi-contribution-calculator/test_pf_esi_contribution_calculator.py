"""Tests for 408 PF & ESI Contribution Calculator."""
import unittest

from pf_esi_contribution_calculator import pf_esi
class T(unittest.TestCase):
    def test_at_ceiling(self):
        r = pf_esi(30000, 50000)
        self.assertEqual(r["employee_pf"], 1800.0); self.assertFalse(r["esi_applies"])
    def test_esi(self):
        r = pf_esi(15000, 20000)
        self.assertEqual(r["employee_esi"], 150.0); self.assertEqual(r["employer_esi"], 650.0)


if __name__ == "__main__":
    unittest.main()
