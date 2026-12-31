"""Tests for 416 Quotation Validity & Escalation Guard."""
import unittest

from quotation_escalation_guard import quotation_status
class T(unittest.TestCase):
    def test_within_validity(self):
        r = quotation_status(100000, "2026-01-01", 30, "2026-01-20")
        self.assertTrue(r["valid"]); self.assertEqual(r["revised_amount"], 100000.0)
    def test_escalation_after_expiry(self):
        r = quotation_status(100000, "2026-01-01", 30, "2026-03-02", 2.0)  # ~30 days expired
        self.assertFalse(r["valid"]); self.assertAlmostEqual(r["revised_amount"], 102000, delta=50)


if __name__ == "__main__":
    unittest.main()
