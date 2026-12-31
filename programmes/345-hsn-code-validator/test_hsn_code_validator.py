"""Tests for 345 HSN Code Validator."""
import unittest

from hsn_code_validator import validate_hsn
class T(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate_hsn("8544")["chapter"], "85")
        self.assertEqual(validate_hsn("998314")["kind"], "SAC")
    def test_invalid(self):
        self.assertFalse(validate_hsn("85A4")["valid"]); self.assertFalse(validate_hsn("123")["valid"])


if __name__ == "__main__":
    unittest.main()
