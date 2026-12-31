"""Tests for 380 Invoice Due Date Calculator."""
import unittest

from invoice_due_date_calculator import invoice_due_date
class T(unittest.TestCase):
    def test_net30(self): self.assertEqual(invoice_due_date("2026-01-01",30)["due_date"], "2026-01-31")
    def test_weekend_roll(self):
        # 2026-01-31 is a Saturday -> rolls to Monday 2026-02-02
        self.assertEqual(invoice_due_date("2026-01-01",30,True)["due_date"], "2026-02-02")


if __name__ == "__main__":
    unittest.main()
