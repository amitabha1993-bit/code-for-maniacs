import unittest
from tsv_to_csv_converter import tsv_to_csv, convert_delimiter
class T(unittest.TestCase):
    def test_tsv(self): self.assertEqual(tsv_to_csv("a\tb\n1\t2"),"a,b\n1,2\n")
    def test_quote(self): self.assertIn('"x,y"',convert_delimiter("x,y;z",";",","))
if __name__=="__main__": unittest.main()
