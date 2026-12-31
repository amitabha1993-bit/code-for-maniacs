"""Tests for 413 Attendance & Loss-of-Pay Deduction."""
import unittest

from attendance_lop_deduction import lop_deduction
class T(unittest.TestCase):
    def test_lop(self):
        r = lop_deduction(31000, 31, 3)
        self.assertEqual(r["lop_deduction"], 3000.0); self.assertEqual(r["payable_gross"], 28000.0)
    def test_full_attendance(self):
        self.assertEqual(lop_deduction(30000, 30, 0)["payable_gross"], 30000.0)


if __name__ == "__main__":
    unittest.main()
