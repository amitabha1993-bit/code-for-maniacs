"""Tests for 346 GSTIN Checksum Validator."""
import unittest

from gstin_checksum_validator import validate_gstin, gstin_check_char
class T(unittest.TestCase):
    def test_known_valid(self):
        self.assertTrue(validate_gstin("27AAPFU0939F1ZV")["valid"])
    def test_bad_checksum_and_pattern(self):
        self.assertFalse(validate_gstin("27AAPFU0939F1ZA")["checksum_ok"])
        self.assertFalse(validate_gstin("27AAPFU0939F1")["valid"])
        self.assertEqual(gstin_check_char("27AAPFU0939F1Z"), "V")


if __name__ == "__main__":
    unittest.main()
