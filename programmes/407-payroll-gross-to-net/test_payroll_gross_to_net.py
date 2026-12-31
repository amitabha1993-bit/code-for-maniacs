"""Tests for 407 Payroll Gross-to-Net Calculator."""
import unittest

from payroll_gross_to_net import gross_to_net
class T(unittest.TestCase):
    def test_higher_salary_no_esi(self):
        r = gross_to_net(40000, 16000, 4000, tds=5000)
        self.assertEqual(r["gross"], 60000); self.assertEqual(r["pf"], 1800.0); self.assertEqual(r["esi"], 0.0)
        self.assertEqual(r["net_pay"], 53000.0)
    def test_esi_applies(self):
        r = gross_to_net(12000, 4000, 2000)
        self.assertEqual(r["esi"], 135.0); self.assertEqual(r["pf"], 1440.0)


if __name__ == "__main__":
    unittest.main()
