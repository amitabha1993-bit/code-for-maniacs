import unittest
from csv_header_normaliser import normalise_headers, rename_rows
class T(unittest.TestCase):
    def test_headers(self): self.assertEqual(normalise_headers(["Customer Name","Qty","Qty"]),["customer_name","qty","qty_2"])
    def test_rename(self): self.assertEqual(rename_rows([{"A B":1}]),[{"a_b":1}])
if __name__=="__main__": unittest.main()
