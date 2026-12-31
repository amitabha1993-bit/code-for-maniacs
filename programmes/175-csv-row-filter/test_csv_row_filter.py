import unittest
from csv_row_filter import filter_rows
class T(unittest.TestCase):
    def test_filter(self):
        rows=[{"c":"Kolkata","q":5},{"c":"Delhi","q":1}]
        self.assertEqual(len(filter_rows(rows,{"q":("ge",5)})),1)
        self.assertEqual(len(filter_rows(rows,{"c":("contains","kol")})),1)
    def test_bad_op(self):
        with self.assertRaises(ValueError): filter_rows([],{"q":("~",1)})
if __name__=="__main__": unittest.main()
