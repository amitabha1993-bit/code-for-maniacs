"""Tests for Time-of-Use Tariff Optimiser."""
import unittest
from time_of_use_tariff_optimiser import *  # noqa: F401,F403


class TestTimeOfUseTariffOptimiser(unittest.TestCase):
    def test_main(self):
        r=tou_compare(0,1000,10,5,8); self.assertEqual(r['tou_bill'],5000.0)

    def test_edge(self):
        with self.assertRaises(ValueError): tou_compare(-1,100,10,5,8)


if __name__ == "__main__":
    unittest.main()
