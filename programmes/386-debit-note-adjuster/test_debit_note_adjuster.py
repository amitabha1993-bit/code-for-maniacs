"""Tests for 386 Debit Note Adjuster."""
import unittest

from debit_note_adjuster import apply_debit_note
class T(unittest.TestCase):
    def test_debit(self):
        r = apply_debit_note(100000, 18, 10000)
        self.assertEqual(r["additional_payable"], 11800.0); self.assertEqual(r["revised_total"], 129800.0)
    def test_balance(self):
        self.assertEqual(apply_debit_note(10000, 0, 5000, already_paid=10000)["balance_due"], 5000.0)


if __name__ == "__main__":
    unittest.main()
