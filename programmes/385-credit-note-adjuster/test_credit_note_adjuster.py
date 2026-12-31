"""Tests for 385 Credit Note Adjuster."""
import unittest

from credit_note_adjuster import apply_credit_note
class T(unittest.TestCase):
    def test_credit(self):
        r = apply_credit_note(100000, 18, 20000)
        self.assertEqual(r["net_payable"], 94400.0); self.assertEqual(r["gst_reversed"], 3600.0)
    def test_refund_and_overcredit(self):
        self.assertEqual(apply_credit_note(10000, 18, 10000, already_paid=11800)["refund_due"], 11800.0)
        with self.assertRaises(ValueError): apply_credit_note(100, 18, 200)


if __name__ == "__main__":
    unittest.main()
