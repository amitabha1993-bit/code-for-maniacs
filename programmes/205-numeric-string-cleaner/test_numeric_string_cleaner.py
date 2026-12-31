import unittest
from numeric_string_cleaner import parse_number
class T(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse_number("₹1,250.50"),1250.5)
        self.assertEqual(parse_number("(300)"),-300.0)
    def test_bad(self):
        with self.assertRaises(ValueError): parse_number("abc")
if __name__=="__main__": unittest.main()
