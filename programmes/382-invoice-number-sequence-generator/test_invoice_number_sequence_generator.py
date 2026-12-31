"""Tests for 382 Invoice Number Sequence Generator."""
import unittest

from invoice_number_sequence_generator import next_invoice_number
class T(unittest.TestCase):
    def test_april_fy(self):
        self.assertEqual(next_invoice_number("INV",6,"2026-04-15")["invoice_number"], "INV/2026-27/0007")
    def test_january_fy(self):
        self.assertEqual(next_invoice_number("INV",0,"2027-01-10")["financial_year"], "2026-27")


if __name__ == "__main__":
    unittest.main()
