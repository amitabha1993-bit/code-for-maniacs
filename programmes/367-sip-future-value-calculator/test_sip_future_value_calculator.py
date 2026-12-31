"""Tests for 367 SIP Future Value Calculator."""
import unittest

from sip_future_value_calculator import sip_future_value
class T(unittest.TestCase):
    def test_sip(self):
        r = sip_future_value(10000, 12, 10)
        self.assertEqual(r["invested"], 1200000); self.assertAlmostEqual(r["future_value"], 2300387, delta=5)
    def test_zero_return(self):
        self.assertEqual(sip_future_value(5000, 0, 2)["future_value"], 120000.0)


if __name__ == "__main__":
    unittest.main()
