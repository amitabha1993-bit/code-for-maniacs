"""Tests for 369 Step-Up SIP Calculator."""
import unittest

from sip_step_up_calculator import step_up_sip
class T(unittest.TestCase):
    def test_step_up_beats_flat_invested(self):
        r = step_up_sip(10000, 10, 12, 10)
        self.assertGreater(r["invested"], 1200000); self.assertGreater(r["future_value"], r["invested"])
    def test_no_step_up(self):
        r = step_up_sip(10000, 0, 0, 5); self.assertEqual(r["future_value"], 600000.0)


if __name__ == "__main__":
    unittest.main()
