import unittest
from date_parser_multi_format import parse_date, parse_many
class T(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(parse_date("31/12/2026"),"2026-12-31")
        self.assertEqual(parse_date("5 Jan 2026"),"2026-01-05")
    def test_bad(self):
        self.assertEqual(parse_many(["nope"])["errors"],["nope"])
        with self.assertRaises(ValueError): parse_date("")
if __name__=="__main__": unittest.main()
