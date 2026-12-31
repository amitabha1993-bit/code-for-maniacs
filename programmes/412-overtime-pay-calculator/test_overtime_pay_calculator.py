"""Tests for 412 Overtime Pay Calculator."""
import unittest

from overtime_pay_calculator import overtime_pay
class T(unittest.TestCase):
    def test_double_rate(self):
        r = overtime_pay(20800, 10); self.assertEqual(r["hourly_rate"], 100.0)
        self.assertEqual(r["overtime_pay"], 2000.0)
    def test_no_overtime(self): self.assertEqual(overtime_pay(30000, 0)["overtime_pay"], 0.0)


if __name__ == "__main__":
    unittest.main()
