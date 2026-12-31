"""Tests for BOQ Switchgear Quantity Estimator."""
import unittest
from boq_switchgear_quantity import *  # noqa: F401,F403


class TestBoqSwitchgearQuantity(unittest.TestCase):
    def test_main(self):
        r=switchgear_boq([(32,3,'MCB'),(32,2,'MCB')]); self.assertEqual(r['items']['MCB 32A'],5)

    def test_edge(self):
        with self.assertRaises(ValueError): switchgear_boq([])


if __name__ == "__main__":
    unittest.main()
