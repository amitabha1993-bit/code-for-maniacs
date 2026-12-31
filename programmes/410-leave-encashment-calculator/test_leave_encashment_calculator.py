"""Tests for 410 Leave Encashment Calculator."""
import unittest

from leave_encashment_calculator import leave_encashment
class T(unittest.TestCase):
    def test_encashment(self):
        r = leave_encashment(52000, 30); self.assertEqual(r["per_day_rate"], 2000.0)
        self.assertEqual(r["amount"], 60000.0)
    def test_zero_days(self): self.assertEqual(leave_encashment(52000, 0)["amount"], 0.0)


if __name__ == "__main__":
    unittest.main()
