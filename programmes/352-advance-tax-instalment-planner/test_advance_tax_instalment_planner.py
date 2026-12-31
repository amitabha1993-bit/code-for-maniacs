"""Tests for 352 Advance Tax Instalment Planner."""
import unittest

from advance_tax_instalment_planner import advance_tax_plan
class T(unittest.TestCase):
    def test_plan(self):
        p = advance_tax_plan(100000)
        self.assertEqual([x["instalment"] for x in p], [15000.0,30000.0,30000.0,25000.0])
    def test_already_paid(self):
        self.assertEqual(advance_tax_plan(100000, 50000)[1]["balance_after_paid"], 0.0)


if __name__ == "__main__":
    unittest.main()
