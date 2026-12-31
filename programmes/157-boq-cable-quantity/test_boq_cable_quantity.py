"""Tests for BOQ Cable Quantity Estimator."""
import unittest
from boq_cable_quantity import *  # noqa: F401,F403


class TestBoqCableQuantity(unittest.TestCase):
    def test_main(self):
        r=cable_boq([100],wastage_percent=0); self.assertEqual(r['with_wastage_m'],100.0)

    def test_edge(self):
        with self.assertRaises(ValueError): cable_boq([])


if __name__ == "__main__":
    unittest.main()
