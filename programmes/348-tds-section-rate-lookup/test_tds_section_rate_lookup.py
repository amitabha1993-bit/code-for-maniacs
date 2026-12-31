"""Tests for 348 TDS Section Rate Lookup."""
import unittest

from tds_section_rate_lookup import tds_amount
class T(unittest.TestCase):
    def test_contractor(self):
        self.assertEqual(tds_amount("194C","individual",100000)["tds"], 1000.0)
        self.assertEqual(tds_amount("194C","company",100000)["tds"], 2000.0)
    def test_professional_and_unknown(self):
        self.assertEqual(tds_amount("194J","company",50000)["net_payable"], 45000.0)
        with self.assertRaises(ValueError): tds_amount("999Z","company",1)


if __name__ == "__main__":
    unittest.main()
